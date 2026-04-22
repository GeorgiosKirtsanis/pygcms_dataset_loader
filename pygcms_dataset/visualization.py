import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_random_sample(dataset):
    """
    dataset: instance of GcMsDataset
    """

    idx = random.randint(0, len(dataset.x_fame_features) - 1)

    chromatogram = dataset.x_2d_chromatograms[idx]
    fame = dataset.x_fame_features[idx]
    bacterium = dataset.y_bacterial_class[idx]
    gram = dataset.y_gram_type[idx]
    concentration = dataset.y_concentration_level[idx]
    filename = dataset.filenames[idx]

    mz = dataset.mz_axes[idx]
    rt = dataset.rt_axes[idx]

    # Chromatogram plot
    plt.figure(figsize=(10, 6))
    plt.imshow(
        chromatogram.T,
        aspect='auto',
        origin='lower',
        cmap='jet',
        extent=[rt[0], rt[-1], mz[0], mz[-1]],
        vmin=0,
        vmax=1e7
    )
    plt.colorbar(label="Intensity")
    plt.ylabel('Mass-to-charge ratio (m/z)')
    plt.xlabel('Retention time (s)')
    plt.title(
        f"{filename}\n"
        f"Class: {bacterium} | Gram: {gram} | "
        f"Concentration: {concentration}"
    )
    plt.tight_layout()
    plt.show()

    # FAME plot
    plt.figure(figsize=(10, 6))
    fame_index = np.arange(1, len(fame) + 1)
    plt.bar(fame_index, fame, alpha=0.7)
    plt.xticks(fame_index)
    plt.xlabel("FAME Index")
    plt.ylabel("Intensity")
    plt.title(f"{filename}\nFAME Features")
    plt.tight_layout()
    plt.show()

    # table
    fame_table = pd.DataFrame({
        "Index": np.arange(1, len(dataset.fame_names) + 1),
        "FAME Name": dataset.fame_names.astype(str),
        "Value": fame
    })

    print(fame_table)

    return idx