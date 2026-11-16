/** @type {import('next').NextConfig} */
const nextConfig = {
  output: "export",
  trailingSlash: true,
  images: { unoptimized: true },
  // dev server smije se otvoriti s mobitela u kućnoj mreži (npm run dev -- -H 0.0.0.0)
  allowedDevOrigins: ["192.168.*.*", "10.*.*.*", "172.*.*.*"],
};
export default nextConfig;
