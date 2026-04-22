from pathlib import Path
import sys

from pygcms_dataset import GCMSDatasetLoader, plot_random_sample


def main(path: str = "./py_gc_ms_bacterial_species_dataset_v1.h5", verbose: bool = True):

    # PATH CHECK
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"HDF5 file not found: {path}")

    # LOAD DATASET
    loader = GCMSDatasetLoader(str(path)).load(verbose=verbose)

    if verbose:
        loader.summary()

    # EXTRACT ARRAYS
    X_2d_chromatograms = loader.x_2d_chromatograms
    X_fame_features = loader.x_fame_features
    y_bacterial_class = loader.y_bacterial_class
    y_gram_type = loader.y_gram_type
    y_concentration_level = loader.y_concentration_level

    # SHAPE CHECK
    print("\nData Shapes: ")
    print(f"X_2d_chromatograms:     {X_2d_chromatograms.shape}")
    print(f"X_fame_features:        {X_fame_features.shape}")
    print(f"y_bacterial_class:      {y_bacterial_class.shape}")
    print(f"y_gram_type:            {y_gram_type.shape}")
    print(f"y_concentration_level:  {y_concentration_level.shape}")

    # CONSISTENCY CHECK
    n_samples = X_2d_chromatograms.shape[0]

    assert all(
        len(arr) == n_samples
        for arr in [
            X_fame_features,
            y_bacterial_class,
            y_gram_type,
            y_concentration_level,
        ]
    ), "Mismatch in number of samples between inputs and labels"

    print("\nDataset consistency check passed")
    print(f"Total samples: {n_samples}")

    # RANDOM VISUALIZATION
    print("\nPlotting a Random Sample...")
    index = plot_random_sample(loader)

    return (
        X_2d_chromatograms,
        X_fame_features,
        y_bacterial_class,
        y_gram_type,
        y_concentration_level,
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)