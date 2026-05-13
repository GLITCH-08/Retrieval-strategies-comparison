from app.services.benchmark_service import BenchmarkService


def main() -> None:
    result = BenchmarkService().run()
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()

