import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Ensure the rendered Layer-1 prompt artifact ships with the /api/chat
  // serverless function (it is read at runtime via fs). Without this, file
  // tracing may not include it on Vercel.
  outputFileTracingIncludes: {
    "/api/chat": ["./prompt/**"],
    // The warmer reads the same artifact to refresh the shared prefix cache.
    "/api/warm": ["./prompt/**"],
  },
};

export default nextConfig;
