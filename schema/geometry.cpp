#include <map>

#include "geometry.h"

std::hash<std::string> hash;

std::size_t vertex::hash() {
  double offset = 1.234567890;
  std::hash<std::string> hash;

  std::ostringstream sstream;
  sstream.precision(11);
  sstream << std::fixed;
  sstream << position.x + offset << " " << position.y + offset << " " << position.z + offset;
  size_t posHash = hash(sstream.str());
  return posHash;
}

void polygonSoup::create_triangular_mesh(pxr::VtIntArray &count,
                                         pxr::VtIntArray &indices,
                                         pxr::VtArray<pxr::GfVec3f> &points) {

  std::map<size_t, unsigned int> vertexIndexMap;

  // loop over polygons
  for(auto polygon : polygons) {
    count.push_back(polygon.size());
    for(auto vertex : polygon) {
      // hash vertex
      auto vhash = vertex.hash();
      // find location of the hash
      auto vhash_pos = vertexIndexMap.find(vhash);

      if(vhash_pos == vertexIndexMap.end()) {
        points.push_back(vertex.position);
        vertexIndexMap[vhash] = points.size();
        indices.push_back(points.size());
      }
      else {
        indices.push_back(vhash_pos->second);
      }
    }
  }
}