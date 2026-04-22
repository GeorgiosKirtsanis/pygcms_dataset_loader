import h5py
import numpy as np


class GCMSDatasetLoader:
    def __init__(self, h5_path):
        self.h5_path = h5_path

        self.x_2d_chromatograms = None
        self.x_fame_features = None
        self.y_bacterial_class = None
        self.y_gram_type = None
        self.y_concentration_level = None

        self.fame_names = None

    def load(self, verbose=True):
        with h5py.File(self.h5_path, "r") as h5f:

            # Global info
            if verbose:
                print("\nGlobal attributes:")
                for k, v in h5f.attrs.items():
                    print(f"{k}: {v}")
                print("\nRoot Keys:", list(h5f.keys()))

            # FAME names
            self.fame_names = np.array(h5f["fame_names"][:])
            if verbose:
                print(f"\nFAME features: {len(self.fame_names)}")

            samples = h5f["samples"]
            keys = list(samples.keys())

            # Containers
            x_chrom, x_fame = [], []
            y_class, y_gram, y_conc = [], [], []
            mz_axes, rt_axes = [], []
            filenames = []

            # Decode helper
            def dec(x):
                return x.decode() if isinstance(x, bytes) else x

            # Loop through samples
            for k in keys:
                grp = samples[k]

                # Data
                x_chrom.append(grp["chromatogram"][:])
                x_fame.append(grp["fame_features"][:])

                # Axes
                mz_axes.append(grp["mz_axis"][:])
                rt_axes.append(grp["rt_axis"][:])

                # Metadata
                filenames.append(dec(grp.attrs.get("filename", k)))
                y_class.append(dec(grp.attrs["classname"]))
                y_gram.append(dec(grp.attrs["gramtype"]))
                y_conc.append(dec(grp.attrs["concentration"]))

            # Convert to numpy
            self.x_2d_chromatograms = np.array(x_chrom)
            self.x_fame_features = np.array(x_fame)

            self.mz_axes = np.array(mz_axes)
            self.rt_axes = np.array(rt_axes)

            self.filenames = np.array(filenames)

            self.y_bacterial_class = np.array(y_class)
            self.y_gram_type = np.array(y_gram)
            self.y_concentration_level = np.array(y_conc)

        return self

    def summary(self):
        print("\nDataset Summary:")

        print("Chromatograms shape: ", self.x_2d_chromatograms.shape)
        print("FAME features shape: ", self.x_fame_features.shape)

        def count(y):
            u, c = np.unique(y, return_counts=True)
            return dict(zip(u, c))

        print("\nBacterial Class: ", count(self.y_bacterial_class))
        print("Gram Type: ", count(self.y_gram_type))
        print("Concentration Level: ", count(self.y_concentration_level))