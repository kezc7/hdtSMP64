// Adapted from Zorkanne33 / YoucefNabil's Discontinuity Guard in November 2026.
#include "hdtDiscontinuityGuard.h"

#include <algorithm>
#include <cfloat>
#include <cmath>

namespace hdt
{
	void DiscontinuityGuard::restart(const btTransform& root)
	{
		m_lastRoot = root;
		m_tracking = true;
	}

	void DiscontinuityGuard::settle()
	{
		m_settling = true;
		m_heldFor = 0.0f;
		m_calmFor = 0.0f;
	}

	DiscontinuityGuard::Finding DiscontinuityGuard::inspect(std::span<const AnimatedBoneMotion> bones, const btTransform& root, float timeStep, const DiscontinuitySettings& settings)
	{
		Finding finding;
		if (!settings.enabled)
			m_settling = false;
		if (!m_tracking || !settings.enabled || !std::isfinite(timeStep) || timeStep <= FLT_EPSILON) {
			restart(root);
			return finding;
		}

		finding.delta = root * m_lastRoot.inverse();
		finding.rootSpeed = (root.getOrigin() - m_lastRoot.getOrigin()).length() / timeStep;
		finding.turnSpeed = btDegrees(finding.delta.getRotation().getAngleShortestPath()) / timeStep;
		m_lastRoot = root;

		// Remove rigid root motion before looking for an animation pose change.
		const float snapDistance = settings.poseSnapSpeedLimit * timeStep;
		const float snapDistance2 = snapDistance * snapDistance;
		float farthest2 = 0.0f;
		for (const auto& bone : bones) {
			++finding.animatedBones;
			const float moved2 = (bone.target - finding.delta * bone.previous).length2();
			farthest2 = std::max(farthest2, moved2);
			if (moved2 > snapDistance2)
				++finding.snappedBones;
		}
		finding.poseSpeed = std::sqrt(farthest2) / timeStep;

		if (m_settling) {
			m_heldFor += timeStep;
			m_calmFor = finding.poseSpeed <= settings.settleSpeedLimit ? m_calmFor + timeStep : 0.0f;
			finding.heldFor = m_heldFor;
			// Wait for a calm quarter-second, with a deadline for actors that keep moving.
			if (m_calmFor < 0.25f && m_heldFor < settings.settleTimeLimit)
				finding.action = Action::kHold;
			else {
				m_settling = false;
				finding.released = true;
			}
			return finding;
		}

		if (finding.snappedBones > 0 && finding.snappedBones * 2 >= finding.animatedBones)
			finding.action = Action::kRestart;
		else if (finding.rootSpeed > settings.teleportSpeedLimit || finding.turnSpeed > settings.teleportTurnLimit)
			finding.action = Action::kCarried;
		return finding;
	}

	void DiscontinuityGuard::carry(btRigidBody& rig, const btTransform& delta)
	{
		const btTransform moved = delta * rig.getWorldTransform();
		rig.setWorldTransform(moved);
		rig.setInterpolationWorldTransform(moved);
		rig.updateInertiaTensor();
		// Animated bones receive their velocities from the following transform read.
		if (!rig.isStaticOrKinematicObject()) {
			const btVector3 linear = delta.getBasis() * rig.getLinearVelocity();
			const btVector3 angular = delta.getBasis() * rig.getAngularVelocity();
			rig.setLinearVelocity(linear);
			rig.setAngularVelocity(angular);
			rig.setInterpolationLinearVelocity(linear);
			rig.setInterpolationAngularVelocity(angular);
		}
	}
}
