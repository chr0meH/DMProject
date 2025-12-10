import time
import random
import pandas as pd
import matplotlib.pyplot as plt
from classes import ListGraph,  MatrixGraph
from boruvka import boruvka


def generate_edges(vertCount, density):
    edges = []
    for i in range(vertCount):
        for j in range(i + 1, vertCount):
            if random.random() < density:
                weight = random.randint(1, 200)
                edges.append((i, j, weight))
    return edges


def run_experiments():
    sizes = range(20, 201, 20)
    densities = [0.1, 0.3, 0.5, 0.7, 0.9]
    repetitions = 50

    data = []

    print("Починаємо ескперименти")

    for n in sizes:
        print(f"Проганяємо розмір: {n}")
        for d in densities:
            total_matrix = 0
            total_list = 0

            for _ in range(repetitions):
                raw_edges = generate_edges(n, d)
                m_graph = MatrixGraph(n)
                for u, v, w in raw_edges:
                    m_graph.add_edge(u, v, w)

                l_graph = ListGraph(n)
                for u, v, w in raw_edges:
                    l_graph.add_edge(u, v, w)

                start = time.perf_counter()
                boruvka(m_graph)
                total_matrix += (time.perf_counter() - start)

                start = time.perf_counter()
                boruvka(l_graph)
                total_list += (time.perf_counter() - start)

            data.append({
                "Size": n,
                "Density": d,
                "Matrix Time": total_matrix / repetitions,
                "List Time": total_list / repetitions
            })

    df = pd.DataFrame(data)
    return df



def plot_results(df):
    densities = df['Density'].unique()

    num_plots = len(densities)
    fig, axes = plt.subplots(1, num_plots, figsize=(20, 5), sharey=False)

    if num_plots == 1: axes = [axes]

    for i, d in enumerate(densities):
        ax = axes[i]

        subset = df[df['Density'] == d]

        ax.plot(subset['Size'], subset['Matrix Time'], marker='o', label='MatrixGraph')
        ax.plot(subset['Size'], subset['List Time'], marker='s', label='ListGraph')

        ax.set_title(f"Density: {d}")
        ax.set_xlabel("Vertices (Size)")
        ax.set_ylabel("Time (seconds)")
        ax.grid(True, linestyle='--', alpha=0.7)
        ax.legend()

    plt.suptitle("Boruvka Algorithm Performance: Matrix vs List Representation", fontsize=16)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    df_results = run_experiments()

    csv_filename = "boruvka_results.csv"
    df_results.to_csv(csv_filename, index=False)
    print(f"Результати успішно збережено у файл: {csv_filename}")
    plot_results(df_results)