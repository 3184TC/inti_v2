import Navbar from "../components/Navbar";

export default function Home() {

  return (
    <>
      <Navbar />

      <main className="min-h-screen bg-slate-950 text-white">

        <section className="max-w-7xl mx-auto py-20 text-center">

          <h1 className="text-6xl font-bold">

            INTIWAYRA

          </h1>

          <p className="mt-4 text-slate-400 text-xl">

            Plataforma de Recursos Energéticos de Bolivia

          </p>

        </section>

      </main>
    </>
  );
}