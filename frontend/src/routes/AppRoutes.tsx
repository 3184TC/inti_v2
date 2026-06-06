import { Routes, Route } from "react-router-dom";

import Home from "../pages/Home";
import Solar from "../pages/Solar";
import Wind from "../pages/Wind";

export default function AppRoutes() {

  return (
    <Routes>

      <Route path="/" element={<Home />} />

      <Route path="/solar" element={<Solar />} />

      <Route path="/wind" element={<Wind />} />

    </Routes>
  );
}