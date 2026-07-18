# from app.session import SmartTutorSession

# if __name__ == "__main__":
#     session = SmartTutorSession()

#     url = input("Enter YouTube URL: ").strip()
#     info = session.load_video(url)

#     print("\nProcessing completed successfully.")
#     print(f"Title: {info['title']}")
#     print(f"Video ID: {info['video_id']}")
#     print(f"Language: {info['language']}")
#     print("\nNow you can chat with this video.")
#     print("Type 'exit' to stop.\n")

#     while True:
#         question = input("Ask a question: ").strip()

#         if question.lower() in {"exit", "quit"}:
#             break

#         result = session.ask(question)

#         print("\nAnswer:\n")
#         print(result["answer"])
#         print()

from app.session import SmartTutorSession

if __name__ == "__main__":
    session = SmartTutorSession()

    url = input("Enter YouTube URL: ").strip()
    info = session.load_video(url)

    print("\nProcessing completed successfully.")
    print(f"Title: {info['title']}")
    print(f"Video ID: {info['video_id']}")
    print(f"Language: {info['language']}")
    print("\nNow you can chat with this video.")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("Ask a question: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("Exiting chat.")
            
            break

        if not question:
            print("Please enter a question.")
            continue

        result = session.ask(question)

        print("\nAnswer:\n")
        print(result["answer"])

        print("\nSources:\n")
        for src in result["sources"]:
            print("-" * 80)
            print(f"Time: {src['start']} - {src['end']}")
            print(f"Distance: {src['distance']}")
            print(src["text"])
        print()