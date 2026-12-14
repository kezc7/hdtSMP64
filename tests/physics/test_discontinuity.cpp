#include <doctest/doctest.h>

#include "hdtDiscontinuityGuard.h"
#include <array>
#include <limits>

using hdt::DiscontinuityGuard;
using hdt::DiscontinuitySettings;
using Action = DiscontinuityGuard::Action;
using Motion = DiscontinuityGuard::AnimatedBoneMotion;

namespace
{
	btTransform rootAt(float x, float angle = 0.0f)
	{
		return btTransform(btQuaternion(btVector3(0, 0, 1), angle), btVector3(x, 0, 0));
	}

	void checkVector(const btVector3& actual, const btVector3& expected)
	{
		CHECK(actual.x() == doctest::Approx(expected.x()).epsilon(0.0001));
		CHECK(actual.y() == doctest::Approx(expected.y()).epsilon(0.0001));
		CHECK(actual.z() == doctest::Approx(expected.z()).epsilon(0.0001));
	}
}

TEST_CASE("normal motion is untouched and teleports are carried relative to the root")
{
	DiscontinuityGuard guard;
	DiscontinuitySettings settings;
	guard.restart(rootAt(0));
	std::array<Motion, 1> bones{ Motion{ btVector3(0, 0, 0), btVector3(1, 0, 0) } };
	CHECK(guard.inspect(bones, rootAt(1), 0.016f, settings).action == Action::kNone);
	bones[0] = { btVector3(1, 0, 0), btVector3(1001, 0, 0) };
	const auto finding = guard.inspect(bones, rootAt(1001), 0.016f, settings);
	CHECK(finding.action == Action::kCarried);
	CHECK(finding.snappedBones == 0);
	checkVector(finding.delta * btVector3(1, 0, 0), btVector3(1001, 0, 0));
}

TEST_CASE("root rotation is removed from pose motion")
{
	DiscontinuityGuard guard;
	guard.restart(rootAt(0));
	const auto root = rootAt(0, SIMD_HALF_PI);
	std::array<Motion, 1> bones{ Motion{ btVector3(50, 0, 0), root * btVector3(50, 0, 0) } };
	const auto finding = guard.inspect(bones, root, 0.016f, {});
	CHECK(finding.action == Action::kCarried);
	CHECK(finding.snappedBones == 0);
	CHECK(finding.poseSpeed == doctest::Approx(0.0f).epsilon(0.001));
}

TEST_CASE("pose restart needs at least half the animated bones")
{
	std::array<Motion, 4> bones;
	for (auto& bone : bones)
		bone = { btVector3(0, 0, 0), btVector3(0, 0, 0) };
	bones[0].target = btVector3(100, 0, 0);
	DiscontinuityGuard guard;
	guard.restart(rootAt(0));
	CHECK(guard.inspect(bones, rootAt(0), 0.016f, {}).action == Action::kNone);
	bones[1].target = btVector3(100, 0, 0);
	CHECK(guard.inspect(bones, rootAt(0), 0.016f, {}).action == Action::kRestart);
}

TEST_CASE("pose restart takes precedence over root teleport carry")
{
	DiscontinuityGuard guard;
	guard.restart(rootAt(0));
	std::array<Motion, 1> bones{ Motion{ btVector3(0, 0, 0), btVector3(1200, 0, 0) } };
	CHECK(guard.inspect(bones, rootAt(1000), 0.016f, {}).action == Action::kRestart);
}

TEST_CASE("settling releases after continuous calm and resets its calm timer on movement")
{
	DiscontinuityGuard guard;
	guard.restart(rootAt(0));
	guard.settle();
	std::array<Motion, 1> bones{ Motion{ btVector3(0, 0, 0), btVector3(0, 0, 0) } };
	CHECK(guard.inspect(bones, rootAt(0), 0.125f, {}).action == Action::kHold);
	bones[0].target = btVector3(50, 0, 0);
	CHECK(guard.inspect(bones, rootAt(0), 0.125f, {}).action == Action::kHold);
	bones[0].previous = bones[0].target;
	CHECK(guard.inspect(bones, rootAt(0), 0.125f, {}).action == Action::kHold);
	const auto finding = guard.inspect(bones, rootAt(0), 0.125f, {});
	CHECK(finding.released);
	CHECK(finding.action == Action::kNone);
	CHECK(finding.heldFor == doctest::Approx(0.5f));
}

TEST_CASE("settling has a deadline and can be disabled")
{
	DiscontinuitySettings settings;
	settings.settleTimeLimit = 0.25f;
	DiscontinuityGuard guard;
	guard.restart(rootAt(0));
	guard.settle();
	std::array<Motion, 1> bones{ Motion{ btVector3(0, 0, 0), btVector3(100, 0, 0) } };
	CHECK(guard.inspect(bones, rootAt(0), 0.125f, settings).action == Action::kHold);
	CHECK(guard.inspect(bones, rootAt(0), 0.125f, settings).released);
	guard.settle();
	settings.settleTimeLimit = 0;
	CHECK(guard.inspect(bones, rootAt(0), 0.016f, settings).released);
}

TEST_CASE("disabled guard tracks root motion and cancels settling")
{
	DiscontinuityGuard guard;
	guard.restart(rootAt(0));
	guard.settle();
	DiscontinuitySettings settings;
	settings.enabled = false;
	CHECK(guard.inspect({}, rootAt(1000), 0.016f, settings).action == Action::kNone);
	settings.enabled = true;
	CHECK(guard.inspect({}, rootAt(1000), 0.016f, settings).action == Action::kNone);
}

TEST_CASE("first read and invalid intervals only rebase tracking")
{
	DiscontinuityGuard guard;
	CHECK(guard.inspect({}, rootAt(1000), 0.016f, {}).action == Action::kNone);
	for (const float interval : { 0.0f, -10.0f, std::numeric_limits<float>::quiet_NaN(), std::numeric_limits<float>::infinity() })
		CHECK(guard.inspect({}, rootAt(2000), interval, {}).action == Action::kNone);
	CHECK(guard.inspect({}, rootAt(2000), 0.016f, {}).action == Action::kNone);
}

TEST_CASE("carrying a dynamic body preserves motion in the rotated frame")
{
	btRigidBody::btRigidBodyConstructionInfo info(1.0f, nullptr, nullptr, btVector3(1, 2, 3));
	btRigidBody rig(info);
	rig.setWorldTransform(rootAt(10));
	rig.setLinearVelocity(btVector3(3, 0, 0));
	rig.setAngularVelocity(btVector3(0, 4, 0));
	const auto delta = rootAt(1000, SIMD_HALF_PI);
	DiscontinuityGuard::carry(rig, delta);
	checkVector(rig.getWorldTransform().getOrigin(), btVector3(1000, 10, 0));
	checkVector(rig.getInterpolationWorldTransform().getOrigin(), rig.getWorldTransform().getOrigin());
	checkVector(rig.getLinearVelocity(), btVector3(0, 3, 0));
	checkVector(rig.getAngularVelocity(), btVector3(-4, 0, 0));
	checkVector(rig.getInterpolationLinearVelocity(), rig.getLinearVelocity());
	checkVector(rig.getInterpolationAngularVelocity(), rig.getAngularVelocity());
	checkVector(rig.getInvInertiaTensorWorld().getRow(0), btVector3(0.5f, 0, 0));
}

TEST_CASE("carrying a kinematic body leaves its velocity for the animation read")
{
	btRigidBody::btRigidBodyConstructionInfo info(0.0f, nullptr, nullptr);
	btRigidBody rig(info);
	rig.setCollisionFlags(btCollisionObject::CF_KINEMATIC_OBJECT);
	rig.setWorldTransform(rootAt(10));
	rig.setLinearVelocity(btVector3(3, 0, 0));
	DiscontinuityGuard::carry(rig, rootAt(1000));
	checkVector(rig.getWorldTransform().getOrigin(), btVector3(1010, 0, 0));
	checkVector(rig.getLinearVelocity(), btVector3(3, 0, 0));
}
