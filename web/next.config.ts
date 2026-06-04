import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Ensure the rendered Layer-1 prompt artifact ships with the /api/chat
  // serverless function (it is read at runtime via fs). Without this, file
  // tracing may not include it on Vercel.
  outputFileTracingIncludes: {
    "/api/chat": ["./prompt/**"],
  },
};

export default nextConfig;
