export default function GrammarPanel({ patterns }) {
  if (!patterns.length) {
    return <p className="text-sm text-slate-500">No grammar patterns found.</p>;
  }

  return (
    <div className="flex flex-col gap-3">
      {patterns.map((pattern, i) => (
        <div key={i} className="rounded-md border border-slate-200 p-3">
          <div className="font-semibold">{pattern.pattern}</div>
          <p className="mt-1 text-sm text-slate-600">{pattern.explanation}</p>
          {pattern.instances?.length > 0 && (
            <ul className="mt-2 flex flex-wrap gap-2">
              {pattern.instances.map((instance, j) => (
                <li
                  key={j}
                  className="rounded bg-slate-100 px-2 py-0.5 text-xs text-slate-700"
                >
                  {instance}
                </li>
              ))}
            </ul>
          )}
        </div>
      ))}
    </div>
  );
}
