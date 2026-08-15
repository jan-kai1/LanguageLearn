import { useState } from "react";

import GrammarPanel from "../components/GrammarPanel.jsx";
import LanguageSelector from "../components/LanguageSelector.jsx";
import TextInput from "../components/TextInput.jsx";
import VocabCard from "../components/VocabCard.jsx";

const API_BASE = "http://localhost:8000";

export default function Analyze() {
  const [text, setText] = useState("");
  const [language, setLanguage] = useState("zh");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function handleSubmit() {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await fetch(`${API_BASE}/parse`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, language }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error ?? "Failed to analyze text.");
      }

      const vocabulary = await Promise.all(
        data.vocabulary.map(async (item) => {
          try {
            const lookupResponse = await fetch(`${API_BASE}/lookup`, {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ word: item.word, language }),
            });
            const entry = await lookupResponse.json();
            return lookupResponse.ok ? { ...item, definitions: entry.definitions } : item;
          } catch {
            return item;
          }
        })
      );

      setResult({ ...data, vocabulary });
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="mx-auto max-w-3xl px-4 py-8">
      <h1 className="text-2xl font-bold text-slate-900">Analyze</h1>

      <div className="mt-4 flex flex-col gap-4">
        <LanguageSelector language={language} onChange={setLanguage} />
        <TextInput
          value={text}
          onChange={setText}
          onSubmit={handleSubmit}
          loading={loading}
        />
      </div>

      {error && (
        <div className="mt-4 rounded-md bg-red-50 p-3 text-sm text-red-700">
          {error}
        </div>
      )}

      {result && (
        <div className="mt-8 flex flex-col gap-8">
          <section>
            <h2 className="text-lg font-semibold text-slate-900">Vocabulary</h2>
            <div className="mt-3 grid grid-cols-1 gap-3 sm:grid-cols-2">
              {result.vocabulary.map((item, i) => (
                <VocabCard key={i} item={item} />
              ))}
            </div>
          </section>

          <section>
            <h2 className="text-lg font-semibold text-slate-900">Grammar Patterns</h2>
            <div className="mt-3">
              <GrammarPanel patterns={result.grammar_patterns} />
            </div>
          </section>
        </div>
      )}
    </div>
  );
}
