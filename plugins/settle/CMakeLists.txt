project(Settle VERSION 1.0.4 LANGUAGES CXX)

get_target_property(COMMONLIB_SRC_DIR CommonLibSSE SOURCE_DIR)
include("${COMMONLIB_SRC_DIR}/cmake/CommonLibSSE.cmake")
add_commonlibsse_plugin(Settle NAME "Settle" AUTHOR "Robert" USE_ADDRESS_LIBRARY SOURCES main.cpp)
target_compile_features(Settle PRIVATE cxx_std_20)
target_compile_definitions(Settle PRIVATE WIN32_LEAN_AND_MEAN NOMINMAX UNICODE _UNICODE)
target_include_directories(Settle PRIVATE "${CMAKE_SOURCE_DIR}/src")
target_precompile_headers(Settle PRIVATE PCH.h)
if(MSVC)
	target_compile_options(Settle PRIVATE /W4 /WX /wd4100 /wd4201 /utf-8 /permissive- /Zi)
	target_link_options(Settle PRIVATE /DEBUG:FULL /INCREMENTAL:NO "/PDBALTPATH:Settle.pdb")
endif()
install(FILES "$<TARGET_FILE:Settle>" "$<TARGET_PDB_FILE:Settle>" DESTINATION "SKSE/Plugins" COMPONENT main)
install(DIRECTORY data/ DESTINATION "." COMPONENT main)
if(COPY_OUTPUT)
	add_custom_command(TARGET Settle POST_BUILD
		COMMAND "${CMAKE_COMMAND}" -E make_directory "${CompiledPluginsPath}/SKSE/Plugins"
		COMMAND "${CMAKE_COMMAND}" -E copy_if_different "$<TARGET_FILE:Settle>" "$<TARGET_PDB_FILE:Settle>" "${CompiledPluginsPath}/SKSE/Plugins"
		VERBATIM)
endif()
