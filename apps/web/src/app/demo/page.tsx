"use client"

import Link from "next/link"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Brain, BookOpen, Target } from "lucide-react"

export default function DemoPage() {
  return (
    <div className="flex min-h-screen flex-col">
      <header className="border-b">
        <div className="container flex h-16 items-center justify-between px-4">
          <Link href="/" className="flex items-center gap-2">
            <Brain className="h-6 w-6 text-primary" />
            <span className="text-xl font-bold">Learning Assistant</span>
          </Link>
          <Link href="/">
            <Button variant="ghost">Volver al inicio</Button>
          </Link>
        </div>
      </header>

      <main className="flex-1">
        <div className="container px-4 py-12">
          <div className="mx-auto max-w-4xl">
            <h1 className="mb-8 text-4xl font-bold">Demo del Sistema</h1>
            
            <div className="space-y-6">
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Target className="h-5 w-5" />
                    Paso 1: Define tu objetivo
                </CardTitle>
                  <CardDescription>
                    Crea un objetivo de aprendizaje personalizado
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <p className="text-muted-foreground">
                    Por ejemplo: "Aprender desarrollo web con React en 12 semanas"
                  </p>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Brain className="h-5 w-5" />
                    Paso 2: Plan generado por IA
                  </CardTitle>
                  <CardDescription>
                    Obtén un plan de estudios estructurado
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <p className="text-muted-foreground">
                    La IA genera módulos semanales con lecciones, recursos y estimaciones de tiempo
                  </p>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <BookOpen className="h-5 w-5" />
                    Paso 3: Aprende y practica
                  </CardTitle>
                  <CardDescription>
                    Accede a recursos curados y evaluaciones
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <p className="text-muted-foreground">
                    Videos de YouTube, artículos, quizzes automáticos y flashcards con sistema SRS
                  </p>
                </CardContent>
              </Card>

              <div className="flex justify-center pt-8">
                <Link href="/register">
                  <Button size="lg">Comenzar ahora</Button>
                </Link>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

