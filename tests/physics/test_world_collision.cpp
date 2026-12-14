#include <doctest/doctest.h>

#include "hdtWorldCollisionValidation.h"

#include <cstddef>
#include <limits>

TEST_CASE("World colliders reject non-finite geometry and material values")
{
	float positions[] = { 0, 0, 0, 10, 0, 0, 0, 10, 0 };
	std::uint32_t indices[] = { 0, 1, 2 };
	hdt::world::ColliderDesc d;
	d.positions = positions;
	d.indices = indices;
	d.vertexCount = 3;
	d.triangleCount = 1;
	REQUIRE(hdt::world::validCollider(d));
	SUBCASE("NaN position") { positions[4] = std::numeric_limits<float>::quiet_NaN(); }
	SUBCASE("infinite position") { positions[4] = std::numeric_limits<float>::infinity(); }
	SUBCASE("NaN friction") { d.friction = std::numeric_limits<float>::quiet_NaN(); }
	SUBCASE("negative margin") { d.margin = -1.f; }
	SUBCASE("infinite penetration") { d.penetration = std::numeric_limits<float>::infinity(); }
	SUBCASE("oversize mesh") { d.vertexCount = 24577; }
	SUBCASE("empty mesh") { d.triangleCount = 0; }
	CHECK_FALSE(hdt::world::validCollider(d));
}

TEST_CASE("Hug parameters preserve defaults when an older client omits appended fields")
{
	hdt::world::HugParams source, result;
	source.size = static_cast<std::uint32_t>(offsetof(hdt::world::HugParams, pull));
	source.linearLimit = 7.f;
	source.pull = 99.f;
	REQUIRE(hdt::world::copyHugParams(&source, result));
	CHECK(result.linearLimit == 7.f);
	CHECK(result.pull == hdt::world::HugParams{}.pull);
	CHECK(result.size == sizeof(result));
}

TEST_CASE("Hug parameters reject invalid solver limits")
{
	hdt::world::HugParams source, result;
	SUBCASE("non-finite spring") { source.linearStiffness = std::numeric_limits<float>::quiet_NaN(); }
	SUBCASE("negative slack") { source.linearLimit = -1.f; }
	SUBCASE("reversed range") { source.tMin = source.tMax + 1.f; }
	SUBCASE("bad damping") { source.damping = 2.f; }
	SUBCASE("short header") { source.size = 1; }
	CHECK_FALSE(hdt::world::copyHugParams(&source, result));
}
