from singleton import CounterSingleton


def main():
    first = CounterSingleton.get_instance()
    second = CounterSingleton.get_instance()

    print(f"같은 인스턴스인가? {first is second}")

    before = second.count
    first.increment()
    after = second.count
    print(f"두 번째 참조에서 읽은 카운터: {before} -> {after}")
    print(f"변경된 상태가 공유되는가? {after == before + 1}")


if __name__ == "__main__":
    main()
