-- LuaJIT FFI binding for the VisionXR native simulation core.
-- Load visionxr_core.dll / libvisionxr_core.so / libvisionxr_core.dylib first.
local ffi = require("ffi")
ffi.cdef[[
typedef unsigned int uint32_t;
typedef int int32_t;
typedef struct vxr_context vxr_context;
uint32_t vxr_abi_version(void);
vxr_context *vxr_create(void);
void vxr_destroy(vxr_context *ctx);
int32_t vxr_start(vxr_context *ctx);
int32_t vxr_stop(vxr_context *ctx);
int32_t vxr_is_running(const vxr_context *ctx);
]]
local C = ffi.load("visionxr_core")
local M = {}
function M.new()
  local ptr = C.vxr_create()
  assert(ptr ~= nil, "VisionXR core allocation failed")
  local obj = { _ptr = ffi.gc(ptr, C.vxr_destroy) }
  function obj:start() return C.vxr_start(self._ptr) == 0 end
  function obj:stop() return C.vxr_stop(self._ptr) == 0 end
  function obj:is_running() return C.vxr_is_running(self._ptr) == 1 end
  return obj
end
return M
