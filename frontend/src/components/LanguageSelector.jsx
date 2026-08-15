const LANGUAGES = [
  { code: "zh", label: "Chinese" },
  { code: "ja", label: "Japanese" },
];

export default function LanguageSelector({ language, onChange }) {
  return (
    <div className="flex gap-2">
      {LANGUAGES.map(({ code, label }) => (
        <button
          key={code}
          type="button"
          onClick={() => onChange(code)}
          className={`px-3 py-1.5 rounded-md text-sm font-medium border ${
            language === code
              ? "bg-slate-900 text-white border-slate-900"
              : "bg-white text-slate-700 border-slate-300 hover:bg-slate-50"
          }`}
        >
          {label}
        </button>
      ))}
    </div>
  );
}
