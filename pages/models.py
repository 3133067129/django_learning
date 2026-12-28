from django.db import models

class Category(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="分类名称",
    )

    description = models.TextField(
        blank=True,
        verbose_name="分类描述"
    )

    def __str__(self):
        return self.name

    
class Product(models.Model):
    name=models.CharField(
        max_length=100,
        verbose_name='商品名称',
    )

    model_id=models.CharField(
        max_length=50,
        verbose_name='产品型号',
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        blank=True,
        null=True,
        verbose_name='商品分类',
    )
    
    sku=models.CharField(
        max_length=50,
        unique=True,
        verbose_name='SKU 编号'
    )
    
    price=models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='商品价格'
    )

    stock=models.PositiveIntegerField(
        default=0,
        verbose_name='库存数量'
    )

    description=models.TextField(
        blank=True,
        verbose_name='商品描述'
    )

    is_published=models.BooleanField(
        default=False,
        verbose_name='是否上架'
        )

    create_time=models.DateTimeField(
        auto_now_add=True,
        verbose_name='创建时间'
    )

    updated_time=models.DateTimeField(
        auto_now=True,
        verbose_name='更新时间'
    )


    def __str__(self):
        return self.name


