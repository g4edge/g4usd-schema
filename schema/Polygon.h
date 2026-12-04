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
    Polygon() {}

    ~Polygon() {}

    void addPoint(GfVec3f &v) {verts.push_back(v);}
    std::size_t vertices_size() {return verts.size(); }
    std::vector<GfVec3f> vertices() { return verts;}

    void triangulate() {
    }

    void reverse() {
        std::vector<GfVec3f> reversed(verts.rbegin(), verts.rend());
        verts.resize(0);
        for (auto v : reversed) {
            verts.push_back(v);
        }
    }

    void print() {
        std::cout << "Polygon " << " " << verts.size() << std::endl;
        for(auto v : verts) {
            std::cout << v[0] << " " << v[1] << " " << v[2] << std::endl;
        }
    }

private:
    std::vector<GfVec3f> verts;

};

PXR_NAMESPACE_CLOSE_SCOPE

#endif //G4_POLYGON_H
