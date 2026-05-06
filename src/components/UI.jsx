import { atom, useAtom } from "jotai";
import { useEffect } from "react";

export const pageAtom = atom(0);

// Cream Centre Hyderabad — 4 leaves, 8 page faces.
// Each "leaf" is one physical paper with two sides.
// When the cover (leaf 0 front) is open, you see leaf 0's back on the LEFT
// and leaf 1's front on the RIGHT — that's the first inner spread.
//
// Leaf 0:  cover            | cert                 (front | back)
// Leaf 1:  68 origins       | 68 craft
// Leaf 2:  68 signature     | a memory
// Leaf 3:  loved by gen.    | closing (back cover)
export const pages = [
  { front: "page-01", back: "page-02" },  // Cover  /  Lab Certificate
  { front: "page-03", back: "page-04" },  // Origins / Craft
  { front: "page-05", back: "page-06" },  // Signature / A Memory
  { front: "page-07", back: "page-08" },  // Loved by Generations / Closing
];

const labels = [
  "Cover",
  "68 Years",
  "Memories",
  "Voices",
  "Back",
];

export const UI = () => {
  const [page, setPage] = useAtom(pageAtom);

  useEffect(() => {
    const audio = new Audio("/audios/page-flip-01a.mp3");
    audio.play().catch(() => {});
  }, [page]);

  return (
    <>
      <main className="pointer-events-none select-none z-10 fixed inset-0 flex justify-between flex-col">
        <div className="pointer-events-auto mt-10 ml-10 flex flex-col items-start gap-2">
          <img
            src="/images/cream-centre-logo.png"
            alt="Cream Centre"
            className="w-44 h-auto opacity-95 select-none drop-shadow-[0_4px_12px_rgba(0,0,0,0.45)]"
            draggable={false}
          />
          <div className="text-[10px] tracking-[0.5em] uppercase text-[#c4ad7e]">
            Hyderabad
          </div>
          <div className="text-[9px] tracking-[0.4em] uppercase text-[#8a6a3a]">
            Vegetarian Legacy · Since 1958
          </div>
        </div>

        <div className="w-full overflow-auto pointer-events-auto flex justify-center pb-8">
          <div className="overflow-auto flex items-center gap-3 max-w-full px-10">
            {[...pages, { back: true }].map((_, index) => (
              <button
                key={index}
                className={`border-transparent hover:border-white/60 transition-all duration-300 px-4 py-2 rounded-full text-[11px] tracking-[0.3em] uppercase shrink-0 border ${
                  index === page
                    ? "bg-white/90 text-black"
                    : "bg-black/30 text-white/80"
                }`}
                onClick={() => setPage(index)}
              >
                {labels[index] || `Spread ${index}`}
              </button>
            ))}
          </div>
        </div>
      </main>

      {/* Background is now plain — no rotating text watermark */}
    </>
  );
};
