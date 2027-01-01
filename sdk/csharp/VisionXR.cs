using System;
using System.Runtime.InteropServices;

namespace VisionXR {
    [StructLayout(LayoutKind.Sequential)]
    public struct Pose {
        public float Px, Py, Pz;
        public float Qx, Qy, Qz, Qw;
        public byte Tracked;
    }

    // Requires the native visionxr_core shared library beside the application
    // or on the platform's normal library search path.
    public sealed class Context : IDisposable {
        private IntPtr handle;
        private const string Library = "visionxr_core";

        [DllImport(Library, CallingConvention = CallingConvention.Cdecl)]
        private static extern IntPtr vxr_create();
        [DllImport(Library, CallingConvention = CallingConvention.Cdecl)]
        private static extern void vxr_destroy(IntPtr ctx);
        [DllImport(Library, CallingConvention = CallingConvention.Cdecl)]
        private static extern int vxr_start(IntPtr ctx);
        [DllImport(Library, CallingConvention = CallingConvention.Cdecl)]
        private static extern int vxr_stop(IntPtr ctx);
        [DllImport(Library, CallingConvention = CallingConvention.Cdecl)]
        private static extern int vxr_is_running(IntPtr ctx);

        public Context() {
            handle = vxr_create();
            if (handle == IntPtr.Zero) throw new InvalidOperationException("VisionXR core allocation failed.");
        }
        public bool Start() => vxr_start(handle) == 0;
        public bool Stop() => vxr_stop(handle) == 0;
        public bool IsRunning => vxr_is_running(handle) == 1;
        public void Dispose() {
            if (handle != IntPtr.Zero) { vxr_destroy(handle); handle = IntPtr.Zero; }
            GC.SuppressFinalize(this);
        }
        ~Context() { Dispose(); }
    }
}
