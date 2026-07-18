from app.rag import ask_question

if __name__ == "__main__":
    video_id = input("Enter video_id: ").strip()
    question = input("Ask a question: ").strip()

    result = ask_question(video_id, question)

    print("\nAnswer:\n")
    print(result["answer"])

    print("\nSources:\n")
    for src in result["sources"]:
        print("-" * 80)
        print(f"Chunk ID: {src['chunk_id']}")
        print(f"Video ID: {src['video_id']}")
        print(f"Time: {src['start']} - {src['end']}")
        print(f"Distance: {src['distance']}")
        print(src["text"])