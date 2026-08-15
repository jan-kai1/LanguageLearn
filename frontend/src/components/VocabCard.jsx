const DIFFICULTY_STYLES = {
  beginner: "bg-green-100 text-green-800",
  intermediate: "bg-amber-100 text-amber-800",
  advanced: "bg-red-100 text-red-800",
};

export default function VocabCard({ item }) {
  return (
    <div className="rounded-md border border-slate-200 p-3">
      <div className="flex items-center justify-between gap-2">
        <span className="text-xl font-semibold">{item.word}</span>
        <span
          className={`rounded px-2 py-0.5 text-xs font-medium ${
            DIFFICULTY_STYLES[item.difficulty] ?? "bg-slate-100 text-slate-700"
          }`}
        >
          {item.difficulty}
        </span>
      </div>
      {item.pos && <div className="mt-1 text-xs text-slate-500">{item.pos}</div>}
      <p className="mt-2 text-sm text-slate-600">{item.context_sentence}</p>
      {item.definitions?.length > 0 && (
        <ul className="mt-2 list-disc pl-4 text-sm text-slate-700">
          {item.definitions.map((definition, i) => (
            <li key={i}>{definition}</li>
          ))}
        </ul>
      )}
    </div>
  );
}
