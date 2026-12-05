//
// Created by Boogert Stewart on 17/08/2025.
//

#include "pxr/base/gf/vec3d.h"
#include <sstream>

#include "polygonSoup.h"

std::hash<std::string> hash;

std::size_t hash_gfvec3d(pxr::GfVec3d const& p) {
    double offset = 1.234567890;
    std::hash<std::string> hash;

    std::ostringstream sstream;
    sstream.precision(11);
    sstream << std::fixed;
    sstream << p.x + offset << " " << p.y + offset << " " << p.z + offset;
    size_t posHash = hash(sstream.str());
    return posHash;
}

void pxr::PolygonSoup::setMeshAttributes(VtArray<GfVec3f> &points,
                                         VtIntArray &vertexCounts,
                                         VtIntArray &vertexIndices) {


    std::map<size_t, unsigned int> vertexHashIndexMap;

    // loop over polygons
    for(auto polygon : polys) {
        vertexCounts.push_back(polygon.vertices_size());
        for(auto vertex : polygon.vertices() ) {
            // hash vertex
            auto vhash = hash_gfvec3d(vertex);
            // find location of the hash
            auto vhash_pos = vertexHashIndexMap.find(vhash);

            if(vhash_pos == vertexHashIndexMap.end()) {
                points.push_back(vertex);
                vertexHashIndexMap[vhash] = points.size() - 1;
                vertexIndices.push_back(points.size() - 1);
            }
            else {
                vertexIndices.push_back(vhash_pos->second);
            }
        }
    }
}

void pxr::PolygonSoup::triangulate() {
    std::vector<pxr::Polygon> polys_tri;

    for (auto p : polys) {
        auto pt = p.triangulate();
        for (auto pti : pt) {
            polys_tri.push_back(pti);
        }
    }

    polys = polys_tri;
}

