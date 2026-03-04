import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Nav
content = content.replace('text-[9px] tracking-[0.6em] uppercase font-light', 'text-[11px] tracking-[0.3em] uppercase font-semibold text-zinc-900')
content = content.replace('text-sm tracking-[1.2em] uppercase font-medium', 'text-base tracking-[0.8em] uppercase font-bold text-zinc-900')

# Hero
content = content.replace('text-[9px] md:text-[11px] uppercase tracking-[1em] text-white/50', 'text-xs md:text-sm uppercase tracking-[0.5em] text-white/90 font-medium text-shadow')

# Shop Items
content = content.replace('text-[8px] uppercase tracking-[0.4em] opacity-0 group-hover:opacity-40', 'text-[11px] font-bold uppercase tracking-widest opacity-0 group-hover:opacity-100 text-zinc-900 bg-white/70 px-4 py-2 rounded backdrop-blur-sm shadow-sm')
content = content.replace('text-[9px] uppercase tracking-[0.5em] text-zinc-400', 'text-xs uppercase tracking-widest text-zinc-600 font-bold')
content = content.replace('text-[11px] uppercase tracking-[0.3em] font-medium', 'text-sm md:text-base uppercase tracking-wider font-bold text-zinc-900')
content = content.replace('text-[11px] tracking-[0.2em] font-light', 'text-sm md:text-base tracking-wider font-bold text-zinc-800')

# Origin
content = content.replace('text-[11px] md:text-[13px] leading-[2.5] uppercase tracking-widest text-zinc-500 mb-16 font-light', 'text-sm md:text-base leading-relaxed uppercase tracking-wider text-zinc-800 mb-16 font-medium')
content = content.replace('text-[9px] tracking-[0.6em] uppercase opacity-40', 'text-xs tracking-widest uppercase text-zinc-700 font-bold')

# Footer
content = content.replace('text-[9px] uppercase tracking-[0.5em] text-zinc-400', 'text-xs uppercase tracking-widest text-zinc-600 font-bold')
content = content.replace('text-[9px] uppercase tracking-[0.6em] mb-10 font-medium text-zinc-800', 'text-sm uppercase tracking-widest mb-10 font-bold text-zinc-900')
content = content.replace('text-[11px] w-full focus:outline-none italic tracking-wider placeholder:text-zinc-300', 'text-sm w-full focus:outline-none italic tracking-wider placeholder:text-zinc-500 text-zinc-900 font-medium p-2 bg-zinc-50')
content = content.replace('text-[8px] uppercase tracking-[0.5em] text-zinc-300', 'text-[11px] uppercase tracking-widest text-zinc-500 font-medium')
content = content.replace('text-[8px] uppercase tracking-[0.4em] text-zinc-300', 'text-[11px] uppercase tracking-widest text-zinc-500 font-semibold')
content = content.replace('text-xs transition-transform duration-500 group-hover:translate-x-2 text-zinc-400', 'text-sm transition-transform duration-500 group-hover:translate-x-2 text-zinc-800 font-bold')

# Modal
content = content.replace('text-[9px] tracking-[0.8em] uppercase opacity-40', 'text-xs tracking-widest uppercase opacity-100 font-bold text-white')
content = content.replace('text-[8px] tracking-[0.6em] uppercase opacity-30', 'text-xs tracking-widest uppercase opacity-90 font-bold text-white')
content = content.replace('text-[9px] tracking-[1em] text-zinc-500', 'text-xs tracking-widest text-zinc-400 font-bold')
content = content.replace('text-sm tracking-[0.6em] mb-16 font-light text-zinc-400', 'text-base tracking-widest mb-16 font-bold text-zinc-200')
content = content.replace('text-[9px] tracking-[0.6em] uppercase mb-8 opacity-40 text-white', 'text-xs tracking-widest uppercase mb-8 opacity-100 text-white font-bold')
content = content.replace('px-8 py-5 text-[10px] tracking-widest uppercase flex-1', 'px-8 py-5 text-xs tracking-widest font-bold uppercase flex-1')
content = content.replace('text-[10px] tracking-[0.8em] uppercase font-bold', 'text-sm md:text-base tracking-[0.3em] px-4 font-extrabold uppercase')
content = content.replace('text-[11px] leading-[2.2] text-zinc-400 tracking-widest font-light', 'text-sm md:text-base leading-relaxed text-zinc-300 tracking-wider font-medium')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated text sizing and contrasts.")
