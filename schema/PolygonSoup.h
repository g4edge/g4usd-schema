//
// Created by Boogert Stewart on 16/08/2025.
//

#ifndef G4_POLYGONSOUP_H
#define G4_POLYGONSOUP_H

#include <vector>

#include "pxr/pxr.h"
#include "pxr/usd/usd/attribute.h"
#include "pxr/base/gf/vec3d.h"

#include "Polygon.h"

PXR_NAMESPACE_OPEN_SCOPE

class PolygonSoup {
public:
    PolygonSoup();

    ~PolygonSoup();

    void addPolygon(Polygon &p) { polys.push_back(p); }

    std::size_t polygons_size() { return polys.size(); }
    std::vector<Polygon> polygons() { return polys; }
    void setMeshAttributes(VtArray<GfVec3f> &points,
                           VtIntArray &vertexCounts,
                           VtIntArray &vertexIndices) {

        // vertex counter from start of polygon soup
        std::size_t i_vert = 0;

        // loop over polygons
        for(auto p : polys) {
            // vertex counter from start of polygon
            std::size_t p_vert = 0 ;
            // loop over vertices
            for(auto v : p.vertices()) {
                points.push_back(v);
                vertexIndices.push_back(i_vert);

                p_vert++;
                i_vert++;
            }
            vertexCounts.push_back(p_vert);
        }
    }

private:
    std::vector<Polygon> polys;

    void triangulate(VtArray<GfVec3f> &points,
                     VtIntArray &vertexCounts,
                     VtIntArray &vertexIndices) { ; }

    void removeDuplicates(VtArray<GfVec3f> &pointsAttr,
                          VtIntArray &vertexCounts,
                          VtIntArray &vertexIndices) { ; }
};

PXR_NAMESPACE_CLOSE_SCOPE

#endif //G4_POLYGONSOUP_H
