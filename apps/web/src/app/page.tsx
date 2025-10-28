import Link from "next/link"
import { Button } from "@/components/ui/button"
import { BookOpen, Brain, Target, TrendingUp } from "lucide-react"

export default function HomePage() {
  return (
    <div className="flex min-h-screen flex-col">
      {/* Hero Section */}
      <header className="border-b">
        <div className="container flex h-16 items-center justify-between px-4">
          <div className="flex items-center gap-2">
            <Brain className="h-6 w-6 text-primary" />
            <span className="text-xl font-bold">Learning Assistant</span>
          </div>
          <nav className="flex items-center gap-4">
            <Link href="/login">
              <Button variant="ghost">Iniciar sesión</Button>
            </Link>
            <Link href="/register">
              <Button>Registrarse</Button>
            </Link>
          </nav>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1">
        <section className="container px-4 py-20">
          <div className="mx-auto max-w-3xl text-center">
            <h1 className="mb-6 text-5xl font-bold tracking-tight">
              Aprende de forma{" "}
              <span className="text-primary">inteligente</span>
            </h1>
            <p className="mb-8 text-xl text-muted-foreground">
              Genera planes de estudio personalizados con IA, accede a recursos
              curados y sigue tu progreso con un sistema de repaso espaciado.
            </p>
            <div className="flex items-center justify-center gap-4">
              <Link href="/register">
                <Button size="lg" className="text-lg">
                  Comenzar gratis
                </Button>
              </Link>
              <Link href="/demo">
                <Button size="lg" variant="outline" className="text-lg">
                  Ver demo
                </Button>
              </Link>
            </div>
          </div>
        </section>

        {/* Features */}
        <section className="border-t bg-muted/50 py-20">
          <div className="container px-4">
            <h2 className="mb-12 text-center text-3xl font-bold">
              ¿Cómo funciona?
            </h2>
            <div className="grid gap-8 md:grid-cols-2 lg:grid-cols-4">
              <div className="flex flex-col items-center text-center">
                <div className="mb-4 rounded-full bg-primary/10 p-4">
                  <Target className="h-8 w-8 text-primary" />
                </div>
                <h3 className="mb-2 text-xl font-semibold">Define tu meta</h3>
                <p className="text-muted-foreground">
                  Describe qué quieres aprender y en cuánto tiempo
                </p>
              </div>
              <div className="flex flex-col items-center text-center">
                <div className="mb-4 rounded-full bg-primary/10 p-4">
                  <Brain className="h-8 w-8 text-primary" />
                </div>
                <h3 className="mb-2 text-xl font-semibold">Plan generado por IA</h3>
                <p className="text-muted-foreground">
                  Recibe un plan personalizado con módulos y recursos
                </p>
              </div>
              <div className="flex flex-col items-center text-center">
                <div className="mb-4 rounded-full bg-primary/10 p-4">
                  <BookOpen className="h-8 w-8 text-primary" />
                </div>
                <h3 className="mb-2 text-xl font-semibold">Aprende y practica</h3>
                <p className="text-muted-foreground">
                  Accede a videos, artículos, quizzes y tarjetas de repaso
                </p>
              </div>
              <div className="flex flex-col items-center text-center">
                <div className="mb-4 rounded-full bg-primary/10 p-4">
                  <TrendingUp className="h-8 w-8 text-primary" />
                </div>
                <h3 className="mb-2 text-xl font-semibold">Sigue tu progreso</h3>
                <p className="text-muted-foreground">
                  Visualiza tu avance y mejora continua
                </p>
              </div>
            </div>
          </div>
        </section>

        {/* CTA */}
        <section className="container px-4 py-20">
          <div className="mx-auto max-w-2xl rounded-lg border bg-card p-12 text-center shadow-lg">
            <h2 className="mb-4 text-3xl font-bold">
              ¿Listo para empezar tu viaje de aprendizaje?
            </h2>
            <p className="mb-8 text-lg text-muted-foreground">
              Únete a miles de estudiantes que aprenden de forma más efectiva
            </p>
            <Link href="/register">
              <Button size="lg" className="text-lg">
                Crear cuenta gratis
              </Button>
            </Link>
          </div>
        </section>
      </main>

      {/* Footer */}
      <footer className="border-t py-8">
        <div className="container px-4 text-center text-sm text-muted-foreground">
          <p>© 2024 Learning Assistant. Todos los derechos reservados.</p>
        </div>
      </footer>
    </div>
  )
}

