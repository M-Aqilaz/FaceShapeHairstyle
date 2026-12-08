import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

const API = process.env.VITE_PROXY_TARGET ?? "https://be-face.portorey.my.id";

export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    allowedHosts: ["fe-face.portorey.my.id"],
    proxy: { "/api": { target: API, changeOrigin: true } },
  },
});
