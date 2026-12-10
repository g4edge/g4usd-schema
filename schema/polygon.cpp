//
// Created by Boogert Stewart on 16/08/2025.
//

#include "polygon.h"

pxr::Polygon::Polygon(pxr::GfVec3f v1,
                      pxr::GfVec3f v2,
                      pxr::GfVec3f v3) {

    verts.push_back(v1);
    verts.push_back(v2);
    verts.push_back(v3);
}

pxr::Polygon::Polygon(pxr::GfVec3f v1,
                      pxr::GfVec3f v2,
                      pxr::GfVec3f v3,
                      pxr::GfVec3f v4) {

    verts.push_back(v1);
    verts.push_back(v2);
    verts.push_back(v3);
    verts.push_back(v4);
}

std::vector<pxr::Polygon> pxr::Polygon::triangulate() {
    std::vector<pxr::Polygon> poly_tri;

    if (verts.size() == 3) {
        poly_tri.push_back(*this);
    }
    if (verts.size() == 4) {
        poly_tri.push_back(pxr::Polygon(verts[0], verts[1], verts[2]));
        poly_tri.push_back(pxr::Polygon(verts[0], verts[2], verts[3]));
    }
    return poly_tri;
}

pxr::Polygon& pxr::Polygon::reverse() {
    std::vector<GfVec3f> reversed(verts.rbegin(), verts.rend());
    verts.resize(0);
    for (auto v : reversed) {
        verts.push_back(v);
    }
    return *this;
}

void pxr::Polygon::print() {
    std::cout << "Polygon " << " " << verts.size() << std::endl;
    for(auto v : verts) {
        std::cout << v[0] << " " << v[1] << " " << v[2] << std::endl;
    }
}
