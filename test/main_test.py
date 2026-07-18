# from app.pipeline import process_video

# if __name__ == "__main__":
#     url = input("Enter YouTube URL: ").strip()
#     result = process_video(url)

#     print("\nProcessing completed successfully.\n")
#     for key, value in result.items():
#         print(f"{key}: {value}")

import torchvision
print(torchvision.__version__)