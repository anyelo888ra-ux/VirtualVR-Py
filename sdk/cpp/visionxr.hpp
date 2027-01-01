#pragma once
#include "visionxr_core.h"
#include <stdexcept>
#include <new>

namespace visionxr {
class Context {
public:
    Context() : handle_(vxr_create()) {
        if (!handle_) throw std::bad_alloc();
    }
    ~Context() { vxr_destroy(handle_); }
    Context(const Context&) = delete;
    Context& operator=(const Context&) = delete;
    Context(Context&& other) noexcept : handle_(other.handle_) { other.handle_ = nullptr; }
    bool start() { return vxr_start(handle_) == 0; }
    bool stop() { return vxr_stop(handle_) == 0; }
    bool running() const { return vxr_is_running(handle_) == 1; }
    vxr_context* native_handle() const { return handle_; }
private:
    vxr_context* handle_;
};
}
