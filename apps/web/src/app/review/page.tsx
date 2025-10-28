"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { ArrowLeft, RotateCcw, Check, X, Brain, Loader2 } from "lucide-react"
import Link from "next/link"
import { api } from "@/lib/api"

export default function ReviewPage() {
  const router = useRouter()
  const [cards, setCards] = useState<any[]>([])
  const [currentIndex, setCurrentIndex] = useState(0)
  const [showAnswer, setShowAnswer] = useState(false)
  const [loading, setLoading] = useState(true)
  const [stats, setStats] = useState({ reviewed: 0, remaining: 0 })

  useEffect(() => {
    const fetchCards = async () => {
      try {
        const response = await api.get("/srs/due", { params: { limit: 20 } })
        setCards(response.data.cards || [])
        setStats({
          reviewed: 0,
          remaining: response.data.cards?.length || 0,
        })
      } catch (err: any) {
        console.error("Error loading cards:", err)
      } finally {
        setLoading(false)
      }
    }

    fetchCards()
  }, [])

  const handleReview = async (grade: number) => {
    const card = cards[currentIndex]
    
    try {
      await api.post("/srs/review", {
        flashcard_id: card.id,
        grade,
      })

      setStats({
        reviewed: stats.reviewed + 1,
        remaining: stats.remaining - 1,
      })

      if (currentIndex < cards.length - 1) {
        setCurrentIndex(currentIndex + 1)
        setShowAnswer(false)
      } else {
        // All cards reviewed
        router.push("/dashboard")
      }
    } catch (err) {
      console.error("Error reviewing card:", err)
    }
  }

  if (loading) {
    return (
      <div className="flex h-screen items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-primary" />
      </div>
    )
  }

  if (cards.length === 0) {
    return (
      <div className="min-h-screen bg-background">
        <header className="border-b">
          <div className="container flex h-16 items-center px-4">
            <Link href="/dashboard">
              <Button variant="ghost" size="sm">
                <ArrowLeft className="mr-2 h-4 w-4" />
                Dashboard
              </Button>
            </Link>
          </div>
        </header>
        <main className="container max-w-2xl px-4 py-8">
          <Card>
            <CardContent className="py-12 text-center">
              <Brain className="h-16 w-16 mx-auto mb-4 text-muted-foreground" />
              <h2 className="text-2xl font-bold mb-2">¡Felicitaciones!</h2>
              <p className="text-muted-foreground mb-6">
                No tienes tarjetas pendientes de revisión
              </p>
              <Link href="/dashboard">
                <Button>Volver al Dashboard</Button>
              </Link>
            </CardContent>
          </Card>
        </main>
      </div>
    )
  }

  const card = cards[currentIndex]

  return (
    <div className="min-h-screen bg-background">
      <header className="border-b">
        <div className="container flex h-16 items-center justify-between px-4">
          <Link href="/dashboard">
            <Button variant="ghost" size="sm">
              <ArrowLeft className="mr-2 h-4 w-4" />
              Salir
            </Button>
          </Link>
          <div className="text-sm text-muted-foreground">
            {stats.reviewed} revisadas • {stats.remaining} restantes
          </div>
        </div>
      </header>

      <main className="container max-w-2xl px-4 py-12">
        {/* Progress */}
        <div className="mb-8">
          <div className="h-2 w-full bg-muted rounded-full overflow-hidden">
            <div 
              className="h-full bg-primary transition-all duration-300"
              style={{ width: `${((currentIndex + 1) / cards.length) * 100}%` }}
            />
          </div>
          <p className="text-sm text-muted-foreground mt-2 text-center">
            Tarjeta {currentIndex + 1} de {cards.length}
          </p>
        </div>

        {/* Flashcard */}
        <Card className="min-h-[400px] cursor-pointer" onClick={() => setShowAnswer(!showAnswer)}>
          <CardHeader className="text-center">
            <CardTitle className="text-sm text-muted-foreground uppercase tracking-wide">
              {showAnswer ? "Respuesta" : "Pregunta"}
            </CardTitle>
          </CardHeader>
          <CardContent className="flex items-center justify-center min-h-[300px]">
            <div className="text-center px-6">
              <p className="text-2xl font-medium">
                {showAnswer ? card.back : card.front}
              </p>
              {!showAnswer && (
                <p className="text-sm text-muted-foreground mt-4">
                  Click para ver la respuesta
                </p>
              )}
            </div>
          </CardContent>
        </Card>

        {/* Review Buttons */}
        {showAnswer && (
          <div className="mt-6 grid grid-cols-4 gap-2">
            <Button
              variant="destructive"
              onClick={() => handleReview(1)}
              className="flex flex-col h-auto py-4"
            >
              <X className="h-6 w-6 mb-1" />
              <span className="text-xs">Mal</span>
              <span className="text-xs opacity-70">Repetir</span>
            </Button>
            <Button
              variant="outline"
              onClick={() => handleReview(2)}
              className="flex flex-col h-auto py-4"
            >
              <RotateCcw className="h-6 w-6 mb-1" />
              <span className="text-xs">Difícil</span>
              <span className="text-xs opacity-70">1 día</span>
            </Button>
            <Button
              variant="outline"
              onClick={() => handleReview(3)}
              className="flex flex-col h-auto py-4"
            >
              <Check className="h-6 w-6 mb-1" />
              <span className="text-xs">Bien</span>
              <span className="text-xs opacity-70">3 días</span>
            </Button>
            <Button
              onClick={() => handleReview(4)}
              className="flex flex-col h-auto py-4 bg-green-600 hover:bg-green-700"
            >
              <Check className="h-6 w-6 mb-1" />
              <span className="text-xs">Fácil</span>
              <span className="text-xs opacity-70">7 días</span>
            </Button>
          </div>
        )}

        {!showAnswer && (
          <div className="mt-6 text-center">
            <Button onClick={() => setShowAnswer(true)} size="lg">
              Mostrar respuesta
            </Button>
          </div>
        )}
      </main>
    </div>
  )
}

