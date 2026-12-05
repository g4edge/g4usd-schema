//
// Boogert Stewart on 16/08/2025.
//

#ifndef G4_POLYGON_H
#define G4_POLYGON_H

#include <vector>
#include <algorithm>
#include <utility>
#include <iostream>

#include "pxr/pxr.h"
#include "pxr/base/gf/vec3d.h"

PXR_NAMESPACE_OPEN_SCOPE

class Polygon {
public:
    Polygon() = default;
    Polygon(GfVec3f v1, GfVec3f v2, GfVec3f v3);
    Polygon(GfVec3f v1, GfVec3f v2, GfVec3f v3, GfVec3f v4);
    ~Polygon() = default;

    void addPoint(GfVec3f &v) {verts.push_back(v);}
    std::size_t vertices_size() {return verts.size(); }
    std::vector<GfVec3f> vertices() { return verts;}

    std::vector<Polygon> triangulate();
    Polygon& reverse();
    void print();

private:
    std::vector<GfVec3f> verts;

};

PXR_NAMESPACE_CLOSE_SCOPE

#endif //G4_POLYGON_H
