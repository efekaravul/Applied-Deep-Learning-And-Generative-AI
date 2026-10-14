"""Kaggle'dan CSV olarak indirilen veri setlerini torchvision formatina ceviren yardimcilar."""

from pathlib import Path
from typing import Callable, Optional

import numpy as np
import pandas as pd
from PIL import Image
from torch.utils.data import Dataset

CIFAR10_CLASSES = [
    "airplane", "automobile", "bird", "cat", "deer",
    "dog", "frog", "horse", "ship", "truck",
]


def _load_cifar10_csv(csv_path: Path) -> tuple[np.ndarray, np.ndarray]:
    """CSV'yi (N, 32, 32, 3) uint8 goruntu + etiket dizisine cevirir.

    Ilk okumadan sonra ayni klasore .npz onbellegi yazar; sonraki yuklemeler saniyeler surer.
    """
    cache_path = csv_path.with_suffix(".npz")
    if cache_path.exists():
        cached = np.load(cache_path)
        return cached["data"], cached["targets"]

    df = pd.read_csv(csv_path, dtype=np.uint8)
    targets = df.pop("label").to_numpy(dtype=np.int64)
    # CSV satirlari kanal-once (3x32x32) siralanmis; torchvision gibi HWC'ye ceviriyoruz.
    data = df.to_numpy().reshape(-1, 3, 32, 32).transpose(0, 2, 3, 1).copy()

    np.savez(cache_path, data=data, targets=targets)
    return data, targets


class CIFAR10CSV(Dataset):
    """`torchvision.datasets.CIFAR10` ile ayni arayuzu veren, Kaggle CSV tabanli veri seti.

    Kaggle'daki test.csv etiket icermedigi icin test seti train.csv'nin son
    `test_size` ornegiyle olusturulur (orijinal CIFAR-10 sirasi zaten karisik).
    """

    def __init__(
        self,
        root: str = "data",
        train: bool = True,
        transform: Optional[Callable] = None,
        target_transform: Optional[Callable] = None,
        test_size: int = 10_000,
    ) -> None:
        data, targets = _load_cifar10_csv(Path(root) / "train.csv")
        split = slice(None, -test_size) if train else slice(-test_size, None)

        self.data = data[split]
        self.targets = targets[split].tolist()
        self.transform = transform
        self.target_transform = target_transform
        self.classes = CIFAR10_CLASSES
        self.class_to_idx = {name: i for i, name in enumerate(CIFAR10_CLASSES)}

    def __len__(self) -> int:
        return len(self.data)

    def __getitem__(self, index: int):
        image, target = Image.fromarray(self.data[index]), self.targets[index]
        if self.transform is not None:
            image = self.transform(image)
        if self.target_transform is not None:
            target = self.target_transform(target)
        return image, target
