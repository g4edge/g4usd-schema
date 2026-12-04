#include <vector>

#include "pxr/base/vt/array.h"
#include "pxr/base/vt/value.h"
#include "pxr/base/gf/vec3d.h"

class vertex {
public:
  vertex(pxr::GfVec3f positionIn) : position(positionIn), normal(pxr::GfVec3f(0, 0, 0)) {};
  vertex(pxr::GfVec3f positionIn, pxr::GfVec3f normalIn) : position(positionIn), normal(normalIn) {};
  std::size_t hash();

  pxr::GfVec3f position;
  pxr::GfVec3f normal;

};

class polygon {
public:
  polygon() {};
  polygon(std::vector<vertex> verticesIn) : vertices(verticesIn) {};
  polygon(const polygon &other) : vertices(other.vertices) {};
  polygon &operator=(const polygon &other) {
    if (this != &other) {
      vertices = other.vertices;
    }
    return *this;
  }
  void add(vertex vertex) { vertices.push_back(vertex); }
  std::size_t size() {return vertices.size();}
  std::vector<vertex>::iterator begin() {return vertices.begin();}
  std::vector<vertex>::iterator end() {return vertices.end();}
  polygon triangle1() {
    std::vector<vertex> t1v;
    t1v.push_back(vertices[0]);
    t1v.push_back(vertices[1]);
    t1v.push_back(vertices[2]);
    return polygon(t1v); }
  polygon triangle2() {
    std::vector<vertex> t2v;
    t2v.push_back(vertices[1]);
    t2v.push_back(vertices[2]);
    t2v.push_back(vertices[4]);
    return polygon(t2v);
  }
private:
  std::vector<vertex> vertices;
};

class polygonSoup {
public:
  polygonSoup() {};
  polygonSoup(std::vector<polygon> polygonsIn) : polygons(polygonsIn) {};
  polygonSoup(const polygonSoup &other) : polygons(other.polygons) {};
  polygonSoup &operator=(const polygonSoup &other) {
    if (this != &other) {
      polygons = other.polygons;
    }
    return *this;
  }
  void add(polygon polygon) {
    if(polygon.size() == 3) {
      polygons.push_back(polygon);
    }
    else if(polygon.size() == 4) {
      polygons.push_back(polygon.triangle1());
      polygons.push_back(polygon.triangle1());
    }
  }
  void create_triangular_mesh(pxr::VtIntArray &count,
                              pxr::VtIntArray &indices,
                              pxr::VtArray<pxr::GfVec3f> &points);
private:
  std::vector<polygon> polygons;

};