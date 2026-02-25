from vector_store import search_similar

results = search_similar("VPN not connecting")

for r in results:
    print("Ticket:", r.page_content)
    print("Resolution:", r.metadata["resolution"])
    print("---")