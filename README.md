# Catching Design Flaws in Code Reviews

This example demonstrates how design flaws, unlike functional bugs, can be overlooked in typical code reviews focused on correctness. It presents two approaches to processing orders: a first version with conditional logic that works but is hard to extend, and a second, improved version using polymorphism that adheres to the Open/Closed Principle, making it more maintainable and scalable. The example highlights the value of design-oriented code reviews in identifying such critical deficiencies early.

## Language

`python`

## How to Run

Save the code as `main.py`.
Run from your terminal: `python main.py`

## Original Article

This example accompanies the Turkish article: [Kod İncelemelerinde Tasarım Tartışmaları: Hatalardan Daha Zor Yakalanan Kritik Eksiklikler](https://fatihsoysal.com/blog/kod-incelemelerinde-tasarim-tartismalari-hatalardan-daha-zor-yakalanan-kritik-eksiklikler/).

## License

MIT — see [LICENSE](LICENSE).
