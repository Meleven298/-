import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud

from config import FILE_PATH, TAT_COL, RUS_COL
from functions import count_words, get_words_list


df = pd.read_csv(FILE_PATH)

df.columns = df.columns.str.replace("\n", " ").str.strip()

df = df.dropna(subset=[TAT_COL, RUS_COL])

df = df[df[TAT_COL].str.strip() != ""]
df = df[df[RUS_COL].str.strip() != ""]

total_sentences = len(df)

print(f"1. Количество предложений: {total_sentences}")

df['tat_word_cnt'] = df[TAT_COL].apply(count_words)
df['rus_word_cnt'] = df[RUS_COL].apply(count_words)

avg_words_tat = df['tat_word_cnt'].mean()
avg_words_rus = df['rus_word_cnt'].mean()

print(f"2. Средняя длина в словах:")
print(f"   Татарский: {avg_words_tat:.2f}")
print(f"   Русский:   {avg_words_rus:.2f}")

df['tat_char_cnt'] = df[TAT_COL].astype(str).apply(len)
df['rus_char_cnt'] = df[RUS_COL].astype(str).apply(len)

avg_chars_tat = df['tat_char_cnt'].mean()
avg_chars_rus = df['rus_char_cnt'].mean()

print(f"3. Средняя длина в символах:")
print(f"   Татарский: {avg_chars_tat:.2f}")
print(f"   Русский:   {avg_chars_rus:.2f}")

tat_words = get_words_list(df[TAT_COL])
top_10_tat = Counter(tat_words).most_common(10)

print(f"4. Топ-10 татарских слов:")

for i, (word, freq) in enumerate(top_10_tat, 1):
    print(f"   {i:2d}. {word:15s} - {freq}")

rus_words = get_words_list(df[RUS_COL])
top_10_rus = Counter(rus_words).most_common(10)

print(f"5. Топ-10 русских слов:")

for i, (word, freq) in enumerate(top_10_rus, 1):
    print(f"   {i:2d}. {word:15s} - {freq}")

df['parallel_coef'] = df['tat_char_cnt'] / df['rus_char_cnt']
avg_parallel_coef = df['parallel_coef'].mean()

print(f"6. Коэффициент параллельности: {avg_parallel_coef:.3f}")
print()

report = f"""=== СТАТИСТИЧЕСКИЙ АНАЛИЗ КОРПУСА ===
Группа: А (Новости)
Источник: Татар-информ

1. Количество предложений: {total_sentences}

2. Средняя длина предложения (в словах):
   Татарский: {avg_words_tat:.2f}
   Русский:   {avg_words_rus:.2f}

3. Средняя длина предложения (в символах с пробелами):
   Татарский: {avg_chars_tat:.2f}
   Русский:   {avg_chars_rus:.2f}

4. ТОП-10 самых частотных слов (татарский):
"""

for i, (word, freq) in enumerate(top_10_tat, 1):
    report += f"   {i:2d}. {word:15s} - {freq}\n"

report += "\n5. ТОП-10 самых частотных слов (русский):\n"
for i, (word, freq) in enumerate(top_10_rus, 1):
    report += f"   {i:2d}. {word:15s} - {freq}\n"

report += f"""
6. Коэффициент параллельности (средний): {avg_parallel_coef:.3f}
=== КОНЕЦ ОТЧЕТА ===
"""

with open("results/report.txt", "w", encoding="utf-8-sig") as f:
    f.write(report)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 2)
plt.hist(df['tat_word_cnt'], bins=15, alpha=0.7, label='Татарский', color='blue', edgecolor='black')
plt.hist(df['rus_word_cnt'], bins=15, alpha=0.7, label='Русский', color='red', edgecolor='black')
plt.xlabel('Длина предложения (количество слов)')
plt.ylabel('Количество предложений')
plt.legend()
plt.title('Распределение длины предложений (в словах)')
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('results/histograms.png', dpi=300, bbox_inches='tight')
plt.close()

text_tat = ' '.join(tat_words)
wordcloud_tat = WordCloud(
    width=800,
    height=400,
    background_color='white',
    colormap='Blues',
    max_words=100
).generate(text_tat)

plt.figure(figsize=(10, 5))
plt.imshow(wordcloud_tat, interpolation='bilinear')
plt.axis('off')
plt.title('Облако слов: Татарский', fontsize=14)
plt.tight_layout()
plt.savefig('results/wordcloud_tatar.png', dpi=300, bbox_inches='tight')
plt.close()

text_rus = ' '.join(rus_words)
wordcloud_rus = WordCloud(
    width=800,
    height=400,
    background_color='white',
    colormap='Reds',
    max_words=100
).generate(text_rus)

plt.figure(figsize=(10, 5))
plt.imshow(wordcloud_rus, interpolation='bilinear')
plt.axis('off')
plt.title('Облако слов: Русский', fontsize=14)
plt.tight_layout()
plt.savefig('results/wordcloud_russian.png', dpi=300, bbox_inches='tight')
plt.close()
