import streamlit as st
import pandas as pd

# 1. Heading
st.title("DNA Analyser")
st.write("Paste a DNA sequence to count its bases and find its GC content.")

# 2. Input box
text = st.text_area("DNA sequence", "ATGCGCTA")

# 3. Clean it: remove spaces and line breaks, make capitals
dna = "".join(text.split()).upper()

# 4. Check it, then calculate and show results
if dna == "":
    st.info("Type or paste a sequence to begin.")
elif set(dna) - set("ATGC"):
    st.error("Use only the letters A, T, G and C.")
else:
    counts = {}
    for base in "ATGC":
        counts[base] = dna.count(base)

    gc = (counts["G"] + counts["C"]) / len(dna) * 100

    st.metric("Length (bases)", len(dna))
    st.metric("GC content", f"{gc:.1f}%")
    st.bar_chart(pd.Series(counts))
