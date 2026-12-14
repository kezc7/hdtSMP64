#pragma once

#include "WorldCollisionAPI.h"

#include <algorithm>
#include <cmath>
#include <cstring>

namespace hdt::world
{
	inline bool copyHugParams(const HugParams* source, HugParams& out)
	{
		if (!source || source->size < sizeof(source->size))
			return false;
		out = HugParams{};
		std::memcpy(&out, source, std::min<std::size_t>(sizeof(out), source->size));
		out.size = sizeof(out);
		for (float value : { out.tMin, out.tMax, out.maxDist, out.linearLimit, out.angularLimit,
				 out.linearStiffness, out.angularStiffness, out.damping, out.backLift, out.pull,
				 out.surface, out.shinMax, out.shinSurface, out.pullFraction, out.kneeT,
				 out.centerBand, out.pullMode, out.frontArc, out.centerBlend, out.longSkirt }) {
			if (!std::isfinite(value))
				return false;
		}
		return out.tMin <= out.tMax && out.maxDist > 0.f && out.linearLimit >= 0.f &&
		       out.angularLimit >= 0.f && out.linearStiffness >= 0.f && out.angularStiffness >= 0.f &&
		       out.damping >= 0.f && out.damping <= 1.f && out.backLift >= 0.f && out.pull >= 0.f &&
		       out.surface >= 0.f && out.shinMax >= 0.f && out.shinSurface >= 0.f &&
		       out.pullFraction >= 0.f && out.centerBand >= 0.f && out.frontArc >= 0.f &&
		       out.frontArc <= 180.f && out.centerBlend >= 0.f && out.longSkirt >= 0.f;
	}

	inline bool validCollider(const ColliderDesc& d)
	{
		if (!d.positions || !d.indices || d.vertexCount < 3 || d.vertexCount > 24576 ||
			d.triangleCount == 0 || d.triangleCount > 8192 ||
			!std::isfinite(d.margin) || d.margin < 0.f ||
			!std::isfinite(d.penetration) || !std::isfinite(d.friction) || d.friction < 0.f)
			return false;
		for (std::uint32_t i = 0; i < d.vertexCount * 3; ++i) {
			if (!std::isfinite(d.positions[i]) || std::abs(d.positions[i]) >= 1.0e7f)
				return false;
		}
		return true;
	}
}
