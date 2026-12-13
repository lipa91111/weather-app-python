
import mediapipe as mp

# Konfiguracja MediaPipe
BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=RunningMode.IMAGE,
    num_hands=1,
    min_hand_detection_confidence=0.3
)

# Uruchomienie detektora
with HandLandmarker.create_from_options(options) as landmarker:

    print("Wczytywanie zdjęcia...")

    image = mp.Image.create_from_file("photo.jpg")

    print("Rozmiar zdjęcia:", image.width, "x", image.height)

    # Rozpoznawanie dłoni
    result = landmarker.detect(image)

    if result.hand_landmarks:

        print("\nWykryto dłoń!")

        hand = result.hand_landmarks[0]

        # Sprawdzenie wyprostowania palców
        index_up = hand[8].y < hand[6].y
        middle_up = hand[12].y < hand[10].y
        ring_up = hand[16].y < hand[14].y
        pinky_up = hand[20].y < hand[18].y

        # Sprawdzenie położenia kciuka
        thumb_up = hand[4].y < hand[3].y
        thumb_down = hand[4].y > hand[3].y

        # 1. Palec wskazujący wyprostowany
        if index_up and not middle_up and not ring_up and not pinky_up:
            print("Palec wskazujacy wyprostowany!")

        # 2. Palec środkowy wyprostowany
        elif middle_up and not index_up and not ring_up and not pinky_up:
            print("Palec srodkowy wyprostowany!")

        # 3. Kciuk do góry
        elif thumb_up and not index_up and not middle_up and not ring_up and not pinky_up:
            print("GEST OK - Kciuk do gory!")

        # 4. Kciuk w dół
        elif thumb_down and not index_up and not middle_up and not ring_up and not pinky_up:
            print("GEST NIE OK - Kciuk w dol!")

        else:
            print("Nie rozpoznano zadnego z wymaganych gestow.")

    else:
        print("Nie wykryto dloni.")
