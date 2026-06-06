import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <header className="bg-slate-900 border-b border-slate-800">
      <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between">

        <h1 className="text-2xl font-bold text-green-400">
          INTIWAYRA
        </h1>

        <nav className="flex gap-8">

          <Link to="/">
            Inicio
          </Link>

          <Link to="/solar">
            Solar
          </Link>

          <Link to="/wind">
            Eólico
          </Link>

        </nav>

      </div>
    </header>
  );
}