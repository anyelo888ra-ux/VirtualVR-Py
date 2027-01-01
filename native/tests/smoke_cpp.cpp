#include "visionxr.hpp"
#include <cassert>
int main() {
    visionxr::Context ctx;
    assert(!ctx.running());
    assert(ctx.start());
    assert(ctx.running());
    assert(ctx.stop());
    assert(!ctx.running());
    return 0;
}
