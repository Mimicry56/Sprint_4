import pytest

from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    def test_set_book_genre_new_book(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')

        assert collector.get_book_genre('Гордость и предубеждение и зомби') == 'Ужасы'

    @pytest.mark.parametrize('name', ['Гордость и предубеждение и зомби и Что делать, если ваш кот хочет вас убить','', ' '])
    def test_add_new_book_invalid_cases(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        initial_count = len(collector.books_genre)

        assert len(collector.books_genre) == initial_count
        assert name not in collector.books_genre


    def test_set_book_genre_book_not_in_books_genre(self):
        collector = BooksCollector()
        collector.set_book_genre('Гордость', 'Ужасы')

        assert collector.get_book_genre('Гордость') is None

    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Романтика')

        assert collector.get_book_genre('Гордость и предубеждение и зомби') == ''

    @pytest.mark.parametrize('name,genre',
                              [
                                  ['Гордость и предубеждение и зомби', 'Ужасы'],
                                  ['Что делать, если ваш кот хочет вас убить', 'Ужасы']
                              ]
                            )
    def test_get_books_with_specific_genre(self,name,genre):
        collector = BooksCollector()
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        result = collector.get_books_with_specific_genre('Ужасы')
        assert 'Гордость и предубеждение и зомби' in result
        assert 'Что делать, если ваш кот хочет вас убить' in result

    @pytest.mark.parametrize('name,genre',
                              [
                                  ['Сказки на ночь', 'Мультфильм'],
                                  ['Что делать, если ваш кот хочет вас убить', 'Ужасы']
    ])
    def test_get_books_for_children(self,name,genre):
        collector = BooksCollector()
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        books_for_kids = collector.get_books_for_children()

        assert 'Сказки на ночь' in books_for_kids  # детская книга есть
        assert 'Что делать, если ваш кот хочет вас убить' not in books_for_kids

    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')

        assert collector.get_list_of_favorites_books() == ['Гордость и предубеждение и зомби']

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        collector.delete_book_from_favorites('Гордость и предубеждение и зомби')

        assert collector.get_list_of_favorites_books() == []

    @pytest.mark.parametrize('name,genre', [
                                  ['Сказки на ночь', 'Мультфильм'],
                                  ['Что делать, если ваш кот хочет вас убить', 'Ужасы'],
                                  ['Один дома', 'Комедия'],
    ])
    def test_multiple_books_in_and_out_of_favorites(self,name,genre):
        collector = BooksCollector()

        collector.add_new_book(name)
        collector.set_book_genre(name,genre)
        collector.add_book_in_favorites(name)
        collector.delete_book_from_favorites(name)

        assert collector.get_list_of_favorites_books() == []
