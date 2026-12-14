#pragma once

#include <BulletDynamics/Dynamics/btRigidBody.h>
#include <span>

namespace hdt
{
	struct DiscontinuitySettings
	{
		bool enabled = true;
		float teleportSpeedLimit = 1500.0f;
		float teleportTurnLimit = 2000.0f;
		float poseSnapSpeedLimit = 1200.0f;
		float settleSpeedLimit = 100.0f;
		float settleTimeLimit = 1.5f;
	};

	class DiscontinuityGuard
	{
	public:
		enum class Action
		{
			kNone,
			kCarried,
			kRestart,
			kHold
		};

		struct AnimatedBoneMotion
		{
			btVector3 previous;
			btVector3 target;
		};

		struct Finding
		{
			Action action = Action::kNone;
			btTransform delta = btTransform::getIdentity();
			float rootSpeed = 0.0f;
			float turnSpeed = 0.0f;
			float poseSpeed = 0.0f;
			int snappedBones = 0;
			int animatedBones = 0;
			bool released = false;
			float heldFor = 0.0f;
		};

		void restart(const btTransform& root);
		void settle();
		Finding inspect(std::span<const AnimatedBoneMotion> bones, const btTransform& root, float timeStep, const DiscontinuitySettings& settings);
		static void carry(btRigidBody& rig, const btTransform& delta);

	private:
		btTransform m_lastRoot = btTransform::getIdentity();
		bool m_tracking = false;
		bool m_settling = false;
		float m_heldFor = 0.0f;
		float m_calmFor = 0.0f;
	};
}
