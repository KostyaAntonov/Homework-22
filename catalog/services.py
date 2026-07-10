from django.core.cache import cache
from .models import Product


def get_products_by_category(category_id):
    """
    Сервисная функция для получения списка продуктов в категории.
    Использует низкоуровневое кэширование с ключом category_{id}.
    TTL = 300 секунд (5 минут).
    """
    cache_key = f'category_{category_id}'

    # Пытаемся получить данные из кэша
    products = cache.get(cache_key)

    if products is None:
        # Если в кэше нет — получаем из БД
        products = list(
            Product.objects.filter(
                category_id=category_id,
                is_published=True
            ).select_related('category', 'owner')
        )
        # Сохраняем в кэш на 300 секунд
        cache.set(cache_key, products, timeout=300)

    return products
