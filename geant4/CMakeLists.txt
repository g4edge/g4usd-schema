#----------------------------------------------------------------------------
# Setup the project
cmake_minimum_required(VERSION 3.16...3.21)
project(geant4usd)

#----------------------------------------------------------------------------
# Find Geant4 package, activating all available Vis drivers by default
# You can set WITH_GEANT4_VIS to OFF via the command line or ccmake/cmake-gui
# to build a batch mode only executable
#
option(WITH_GEANT4_VIS "Build example with Geant4 Vis drivers" ON)
if(WITH_GEANT4_VIS)
    find_package(Geant4 REQUIRED gdml vis_all)
else()
    find_package(Geant4 REQUIRED gdml)
endif()

#----------------------------------------------------------------------------
# Add external 3rd party libraries
#
find_package(PXR REQUIRED usd usdGeom usdShade g4)

#----------------------------------------------------------------------------
# Setup Geant4 include directories and compile definitions
#
include(${Geant4_USE_FILE})


#----------------------------------------------------------------------------
# Locate sources and headers for this project
#
include_directories(${PROJECT_SOURCE_DIR}/include ${Geant4_INCLUDE_DIR})

file(GLOB Geant4USDSources ${PROJECT_SOURCE_DIR}/src/*cc)
file(GLOB Geant4USDIncludes ${PROJECT_SOURCE_DIR}/include/*.hh)
add_library(g4usd SHARED ${Geant4USDSources} ${Geant4USDHeaders})
target_compile_options(g4usd PRIVATE -Werror )
target_link_libraries(g4usd ${Geant4_LIBRARIES} /Users/stewart.boogert/Physics/coderepos/g4edge/OpenUSD-build/build/OpenUSD/extras/g4/g4.dylib usd usdGeom usdShade)

file(GLOB Geant4USDTestSources ${PROJECT_SOURCE_DIR}/test/*cc)
file(GLOB Geant4USDTestHeaders ${PROJECT_SOURCE_DIR}/test/*hh)
add_executable(test_g4usd ${Geant4USDTestSources} ${Geant4USDTestHeaders})
target_compile_options(test_g4usd PRIVATE -Werror)
target_link_libraries(test_g4usd ${Geant4_LIBRARIES} g4usd /Users/stewart.boogert/Physics/coderepos/g4edge/OpenUSD-build/build/OpenUSD/extras/g4/g4.dylib)
