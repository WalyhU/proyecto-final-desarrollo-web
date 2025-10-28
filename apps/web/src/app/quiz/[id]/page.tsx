"use client"

import { useEffect, useState } from "react"
import { useParams, useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { ArrowLeft, CheckCircle2, XCircle, Loader2, Trophy, Brain } from "lucide-react"
import Link from "next/link"
import { api } from "@/lib/api"

export default function QuizPage() {
  const params = useParams()
  const router = useRouter()
  const quizId = params.id as string
  
  const [quiz, setQuiz] = useState<any>(null)
  const [questions, setQuestions] = useState<any[]>([])
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [answers, setAnswers] = useState<Record<number, string>>({})
  const [submitted, setSubmitted] = useState(false)
  const [result, setResult] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchQuiz = async () => {
      try {
        const response = await api.get(`/quizzes/${quizId}`)
        setQuiz(response.data)
        setQuestions(response.data.questions || [])
      } catch (err: any) {
        console.error("Error loading quiz:", err)
      } finally {
        setLoading(false)
      }
    }

    if (quizId) {
      fetchQuiz()
    }
  }, [quizId])

  const handleAnswer = (questionId: number, answer: string) => {
    setAnswers({ ...answers, [questionId]: answer })
  }

  const handleSubmit = async () => {
    try {
      const response = await api.post(`/quizzes/${quizId}/attempt`, {
        answers: Object.entries(answers).map(([questionId, answer]) => ({
          question_id: parseInt(questionId),
          answer,
        })),
      })
      
      setResult(response.data)
      setSubmitted(true)
    } catch (err: any) {
      console.error("Error submitting quiz:", err)
    }
  }

  if (loading) {
    return (
      <div className="flex h-screen items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-primary" />
      </div>
    )
  }

  if (!quiz) {
    return (
      <div className="flex h-screen flex-col items-center justify-center">
        <p className="text-lg">Quiz no encontrado</p>
        <Link href="/dashboard" className="mt-4">
          <Button>Volver al dashboard</Button>
        </Link>
      </div>
    )
  }

  if (submitted && result) {
    const passed = result.score >= (quiz.passing_score || 0.7)
    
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

        <main className="container max-w-3xl px-4 py-8">
          <Card className={passed ? "border-green-500" : "border-yellow-500"}>
            <CardHeader className="text-center">
              {passed ? (
                <Trophy className="h-16 w-16 text-green-500 mx-auto mb-4" />
              ) : (
                <Brain className="h-16 w-16 text-yellow-500 mx-auto mb-4" />
              )}
              <CardTitle className="text-3xl">
                {passed ? "¡Felicitaciones!" : "Buen intento"}
              </CardTitle>
              <CardDescription>
                {passed 
                  ? "Has aprobado el quiz" 
                  : "Sigue practicando para mejorar"}
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              <div className="grid gap-4 md:grid-cols-3">
                <div className="text-center p-4 bg-muted rounded-lg">
                  <div className="text-3xl font-bold text-primary">
                    {Math.round(result.score * 100)}%
                  </div>
                  <div className="text-sm text-muted-foreground">Puntuación</div>
                </div>
                <div className="text-center p-4 bg-muted rounded-lg">
                  <div className="text-3xl font-bold text-primary">
                    {result.correct_answers || 0}
                  </div>
                  <div className="text-sm text-muted-foreground">Correctas</div>
                </div>
                <div className="text-center p-4 bg-muted rounded-lg">
                  <div className="text-3xl font-bold text-muted-foreground">
                    {questions.length - (result.correct_answers || 0)}
                  </div>
                  <div className="text-sm text-muted-foreground">Incorrectas</div>
                </div>
              </div>

              {/* Review Answers */}
              <div className="space-y-4">
                <h3 className="text-lg font-semibold">Revisión de Respuestas</h3>
                {questions.map((question: any, idx: number) => {
                  const userAnswer = answers[question.id]
                  const isCorrect = userAnswer === question.correct_answer
                  
                  return (
                    <Card key={question.id} className={isCorrect ? "border-green-200" : "border-red-200"}>
                      <CardHeader>
                        <div className="flex items-start justify-between">
                          <CardTitle className="text-base">
                            {idx + 1}. {question.prompt}
                          </CardTitle>
                          {isCorrect ? (
                            <CheckCircle2 className="h-5 w-5 text-green-500 flex-shrink-0" />
                          ) : (
                            <XCircle className="h-5 w-5 text-red-500 flex-shrink-0" />
                          )}
                        </div>
                      </CardHeader>
                      <CardContent className="space-y-2">
                        <div className="text-sm">
                          <span className="font-medium">Tu respuesta: </span>
                          <span className={isCorrect ? "text-green-600" : "text-red-600"}>
                            {userAnswer || "No respondida"}
                          </span>
                        </div>
                        {!isCorrect && (
                          <div className="text-sm">
                            <span className="font-medium">Respuesta correcta: </span>
                            <span className="text-green-600">{question.correct_answer}</span>
                          </div>
                        )}
                        {question.explanation && (
                          <div className="mt-3 p-3 bg-muted rounded text-sm">
                            <span className="font-medium">Explicación: </span>
                            {question.explanation}
                          </div>
                        )}
                      </CardContent>
                    </Card>
                  )
                })}
              </div>

              <div className="flex gap-3">
                <Button variant="outline" onClick={() => window.location.reload()}>
                  Reintentar Quiz
                </Button>
                <Link href="/dashboard" className="flex-1">
                  <Button className="w-full">Volver al Dashboard</Button>
                </Link>
              </div>
            </CardContent>
          </Card>
        </main>
      </div>
    )
  }

  const question = questions[currentQuestion]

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
            Pregunta {currentQuestion + 1} de {questions.length}
          </div>
        </div>
      </header>

      <main className="container max-w-3xl px-4 py-8">
        <div className="mb-6">
          <h1 className="text-3xl font-bold mb-2">{quiz.title}</h1>
          {quiz.description && (
            <p className="text-muted-foreground">{quiz.description}</p>
          )}
        </div>

        {/* Progress Bar */}
        <div className="mb-8">
          <div className="h-2 w-full bg-muted rounded-full overflow-hidden">
            <div 
              className="h-full bg-primary transition-all duration-300"
              style={{ width: `${((currentQuestion + 1) / questions.length) * 100}%` }}
            />
          </div>
        </div>

        {question && (
          <Card>
            <CardHeader>
              <CardTitle className="text-xl">{question.prompt}</CardTitle>
              {question.type && (
                <CardDescription className="capitalize">
                  Tipo: {question.type.replace('_', ' ')}
                </CardDescription>
              )}
            </CardHeader>
            <CardContent className="space-y-4">
              {question.options && question.options.length > 0 ? (
                <div className="space-y-2">
                  {question.options.map((option: string, idx: number) => (
                    <button
                      key={idx}
                      onClick={() => handleAnswer(question.id, option)}
                      className={`w-full text-left p-4 rounded-lg border-2 transition-colors ${
                        answers[question.id] === option
                          ? "border-primary bg-primary/5"
                          : "border-border hover:border-primary/50"
                      }`}
                    >
                      <div className="flex items-center gap-3">
                        <div className={`w-5 h-5 rounded-full border-2 flex items-center justify-center ${
                          answers[question.id] === option
                            ? "border-primary bg-primary"
                            : "border-border"
                        }`}>
                          {answers[question.id] === option && (
                            <div className="w-2 h-2 rounded-full bg-white" />
                          )}
                        </div>
                        <span>{option}</span>
                      </div>
                    </button>
                  ))}
                </div>
              ) : (
                <div className="space-y-2">
                  <label className="text-sm font-medium">Tu respuesta:</label>
                  <textarea
                    className="w-full rounded-md border px-3 py-2 min-h-[100px]"
                    value={answers[question.id] || ""}
                    onChange={(e) => handleAnswer(question.id, e.target.value)}
                    placeholder="Escribe tu respuesta aquí..."
                  />
                </div>
              )}

              <div className="flex gap-3 pt-4">
                <Button
                  variant="outline"
                  onClick={() => setCurrentQuestion(Math.max(0, currentQuestion - 1))}
                  disabled={currentQuestion === 0}
                >
                  Anterior
                </Button>
                
                {currentQuestion < questions.length - 1 ? (
                  <Button
                    onClick={() => setCurrentQuestion(currentQuestion + 1)}
                    className="flex-1"
                  >
                    Siguiente
                  </Button>
                ) : (
                  <Button
                    onClick={handleSubmit}
                    className="flex-1"
                    disabled={Object.keys(answers).length < questions.length}
                  >
                    Enviar Quiz
                  </Button>
                )}
              </div>
            </CardContent>
          </Card>
        )}
      </main>
    </div>
  )
}

