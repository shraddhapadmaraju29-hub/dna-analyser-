# DNA Analyser

A simple web app that analyses a DNA sequence, built with Python and Streamlit.

## What it does

- Shows the sequence length
- Counts A, T, G and C, and plots them as a bar chart
- Calculates GC content (the percentage of bases that are G or C)
- Ignores spaces, line breaks and lowercase, and flags invalid letters

## Why GC content matters

G and C pairs make DNA more heat-stable than A and T pairs, mainly because of stronger base stacking. GC content is used when designing PCR primers.

## Run it on your computer

```
pip install -r requirements.txt
streamlit run app.py
```

## Example

Input `ATGCGCTA` gives a length of 8 and a GC content of 50.0%.

## Note

Built as a beginner learning project, with AI assistance.
