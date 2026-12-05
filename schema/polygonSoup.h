//
// Created by Boogert Stewart on 16/08/2025.
//

#ifndef G4_POLYGONSOUP_H
#define G4_POLYGONSOUP_H

#include <vector>

#include "pxr/pxr.h"
#include "pxr/usd/usd/attribute.h"
#include "pxr/base/gf/vec3d.h"

#include "polygon.h"

PXR_NAMESPACE_OPEN_SCOPE

class PolygonSoup {
public:
    PolygonSoup() = default;
    ~PolygonSoup() = default;

    void addPolygon(Polygon &p) { polys.push_back(p); }

    std::size_t polygons_size() { return polys.size(); }
    std::vector<Polygon>& polygons() { return polys; }
    void setMeshAttributes(VtArray<GfVec3f>& points,
                           VtIntArray& vertexCounts,
                           VtIntArray& vertexIndices);
    void triangulate();
private:
    std::vector<Polygon> polys;

};

PXR_NAMESPACE_CLOSE_SCOPE

#endif //G4_POLYGONSOUP_H
