# Rozpoznawanie gestów dłoni

Program `hand_gestures.py` używa kamery CSI Raspberry Pi i MediaPipe do
rozpoznawania otwartej dłoni, pięści oraz kciuka w górę. Model jest pobierany
automatycznie przy pierwszym uruchomieniu i zapisywany w `~/.cache`. Obraz
z kamery i rozpoznany gest są widoczne w oknie podglądu; naciśnij `q`, aby
zakończyć.

Picamera2 jest dostarczane przez Raspberry Pi OS. Użyj tego samego środowiska
`.venv` co w pozostałych zadaniach. Musi ono widzieć pakiety systemowe; nowe
środowisko utwórz z `--system-site-packages`. Dla istniejącego `.venv` ustaw
`include-system-site-packages = true` w `.venv/pyvenv.cfg`.

```bash
sudo apt install python3-picamera2
source .venv/bin/activate
python -m pip install -r requirements.txt
python Kamera/hand_gestures.py
```

Wymagane jest połączenie z internetem przy pierwszym uruchomieniu, aby pobrać
model rozpoznawania gestów.
