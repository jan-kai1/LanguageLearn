export default function TextInput({ value, onChange, onSubmit, loading }) {
  return (
    <div className="flex flex-col gap-3">
      <textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder="Paste a passage of Chinese or Japanese text..."
        rows={8}
        className="w-full rounded-md border border-slate-300 p-3 text-lg focus:outline-none focus:ring-2 focus:ring-slate-400"
      />
      <button
        type="button"
        onClick={onSubmit}
        disabled={loading || !value.trim()}
        className="self-start rounded-md bg-slate-900 px-4 py-2 text-sm font-medium text-white disabled:opacity-40"
      >
        {loading ? "Analyzing..." : "Analyze"}
      </button>
    </div>
  );
}
