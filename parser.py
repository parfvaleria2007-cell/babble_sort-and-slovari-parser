# Парсер логов. Файл logs.txt должен лежать в той же папке.

ip_counts = {}       # IP -> сколько раз встретился
status_counts = {}   # статус-код -> сколько раз
path_counts = {}     # путь -> сколько раз
total_bytes = 0      # общий размер ответов
total = 0            # всего запросов


# нужна для сортировки: берёт из пары (ключ, количество) количество
def get_count(pair):
    return pair[1]


with open("logs.txt", encoding="utf-8") as file:
    for line in file:
        if line.strip() == "":       # пропускаем пустые строки
            continue

        # режем строку по кавычкам
        left, _, rest = line.partition('"')
        request, _, right = rest.partition('"')

        ip = left.split()[0]         # первое слово слева
        path = request.split()[1]    # GET /путь HTTP/1.1
        status = right.split()[0]    # после кавычек: статус
        size = int(right.split()[1]) # и размер ответа

        ip_counts[ip] = ip_counts.get(ip, 0) + 1
        status_counts[status] = status_counts.get(status, 0) + 1
        path_counts[path] = path_counts.get(path, 0) + 1
        total_bytes += size
        total += 1


print("Топ-5 IP-адресов:")
top_ips = sorted(ip_counts.items(), key=get_count, reverse=True)
for ip, count in top_ips[:5]:
    print(f"{ip} — запросов: {count} ({count / total * 100:.1f}%)")

print("Статус-коды:")
top_statuses = sorted(status_counts.items(), key=get_count, reverse=True)
for status, count in top_statuses:
    print(f"{status} — запросов: {count} ({count / total * 100:.1f}%)")

print("Самые популярные пути:")
top_paths = sorted(path_counts.items(), key=get_count, reverse=True)
for path, count in top_paths[:3]:
    print(f"{path} — запросов: {count}")

print(f"Общий размер ответа: {total_bytes} байт")
