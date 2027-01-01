# Data Dictionary

This document describes the nine CSV files of the Olist Brazilian E-Commerce dataset stored in `data/raw/`.

## How to read the key labels

- **Primary key (PK):** the column, or combination of columns, that identifies one row.
- **Foreign key (FK):** a column that refers to a key in another table.

CSV files do not enforce keys. The keys listed here are logical keys and should be checked for uniqueness and unmatched values before analysis.

## 1. olist_customers_dataset.csv

**One row represents:** a customer record associated with an order.

| Column | Meaning | Key |
|---|---|---|
| `customer_id` | Identifier of the customer record used by an order | PK |
| `customer_unique_id` | Identifier of the person, used to recognise them across orders | |
| `customer_zip_code_prefix` | First digits of the customer's ZIP code | Links to geolocation (not a strict FK) |
| `customer_city` | Customer's city | |
| `customer_state` | Customer's state abbreviation | |

**`customer_id` and `customer_unique_id` are different.** A returning person can have a new `customer_id` for each order, while `customer_unique_id` stays the same. Use `customer_unique_id` to count unique customers or find repeat buyers.

## 2. olist_geolocation_dataset.csv

**One row represents:** a location point recorded for a ZIP code prefix.

| Column | Meaning | Key |
|---|---|---|
| `geolocation_zip_code_prefix` | First digits of a ZIP code | Not unique |
| `geolocation_lat` | Latitude | |
| `geolocation_lng` | Longitude | |
| `geolocation_city` | City name | |
| `geolocation_state` | State abbreviation | |

**This table has no reliable primary key.** One ZIP prefix can have multiple records with different coordinates or city spellings. Reduce it to one row per prefix before joining it to customers or sellers, otherwise rows will be multiplied.

## 3. olist_order_items_dataset.csv

**One row represents:** one item unit within an order.

| Column | Meaning | Key |
|---|---|---|
| `order_id` | Order that contains the item | PK (part), FK to orders |
| `order_item_id` | Item's sequence number within the order | PK (part) |
| `product_id` | Product that was bought | FK to products |
| `seller_id` | Seller of the item | FK to sellers |
| `shipping_limit_date` | Deadline for the seller to hand the item to the logistics partner | |
| `price` | Item price in Brazilian reais (BRL) | |
| `freight_value` | Freight charge for the item in BRL | |

**Primary key:** `order_id` + `order_item_id`.

There is no quantity column. Two units of the same product appear as two rows. `order_item_id` is a position within the order, not a quantity or a product identifier.

## 4. olist_order_payments_dataset.csv

**One row represents:** one payment entry for an order.

| Column | Meaning | Key |
|---|---|---|
| `order_id` | Order being paid for | PK (part), FK to orders |
| `payment_sequential` | Sequence number of the payment within the order | PK (part) |
| `payment_type` | Payment method, such as credit card or boleto | |
| `payment_installments` | Number of installments chosen | |
| `payment_value` | Amount of this payment entry in BRL | |

**Primary key:** `order_id` + `payment_sequential`.

An order can have several payment entries. Sum `payment_value` by `order_id` to get the total recorded payment for an order.

## 5. olist_order_reviews_dataset.csv

**One row represents:** a review record linked to an order.

| Column | Meaning | Key |
|---|---|---|
| `review_id` | Review identifier | PK (part, to be verified) |
| `order_id` | Order being reviewed | PK (part, to be verified), FK to orders |
| `review_score` | Rating from 1 (lowest) to 5 (highest) | |
| `review_comment_title` | Optional title written by the customer | |
| `review_comment_message` | Optional written comment | |
| `review_creation_date` | Date the satisfaction survey was sent | |
| `review_answer_timestamp` | Date and time the customer answered | |

**Do not assume `review_id` is unique.** The same value can appear with more than one order, and an order can have more than one review record. Check whether `review_id` + `order_id` is unique before using it as the primary key.

## 6. olist_orders_dataset.csv

**One row represents:** one order.

| Column | Meaning | Key |
|---|---|---|
| `order_id` | Order identifier | PK |
| `customer_id` | Customer record for the order | FK to customers |
| `order_status` | Order status, such as delivered, shipped or canceled | |
| `order_purchase_timestamp` | When the purchase was made | |
| `order_approved_at` | When payment was approved | |
| `order_delivered_carrier_date` | When the order was handed to the carrier | |
| `order_delivered_customer_date` | When the order reached the customer | |
| `order_estimated_delivery_date` | Estimated delivery date given at purchase | |

Some date values can be missing, for example when an order has not reached that stage.

## 7. olist_products_dataset.csv

**One row represents:** one product.

| Column | Meaning | Key |
|---|---|---|
| `product_id` | Product identifier | PK |
| `product_category_name` | Category name in Portuguese | Links to category translation |
| `product_name_lenght` | Number of characters in the product name | |
| `product_description_lenght` | Number of characters in the product description | |
| `product_photos_qty` | Number of published product photos | |
| `product_weight_g` | Weight in grams | |
| `product_length_cm` | Length in centimetres | |
| `product_height_cm` | Height in centimetres | |
| `product_width_cm` | Width in centimetres | |

The spelling `lenght` comes from the source files and is intentionally unchanged.

## 8. olist_sellers_dataset.csv

**One row represents:** one seller.

| Column | Meaning | Key |
|---|---|---|
| `seller_id` | Seller identifier | PK |
| `seller_zip_code_prefix` | First digits of the seller's ZIP code | Links to geolocation (not a strict FK) |
| `seller_city` | Seller's city | |
| `seller_state` | Seller's state abbreviation | |

## 9. product_category_name_translation.csv

**One row represents:** one category name and its English translation.

| Column | Meaning | Key |
|---|---|---|
| `product_category_name` | Category name in Portuguese | PK |
| `product_category_name_english` | Category name in English | |

Some products may have a missing category or a category without a translation. Use a left join from products to keep them.

## Table relationships

The orders table is the centre of the transaction data.

```text
customers ── orders ──┬── order_items ──┬── products ── category translation
                      │                 └── sellers
                      ├── order_payments
                      └── order_reviews

customers and sellers ···· geolocation (by ZIP code prefix)
```

| From | To | Join columns | Relationship |
|---|---|---|---|
| customers | orders | `customer_id` | One customer record per order |
| orders | order_items | `order_id` | One order to zero or more items |
| orders | order_payments | `order_id` | One order to zero or more payment entries |
| orders | order_reviews | `order_id` | One order to zero or more review records |
| products | order_items | `product_id` | One product to zero or more items |
| sellers | order_items | `seller_id` | One seller to zero or more items |
| category translation | products | `product_category_name` | One category to zero or more products |
| geolocation | customers | `geolocation_zip_code_prefix` = `customer_zip_code_prefix` | Possible many-to-many match |
| geolocation | sellers | `geolocation_zip_code_prefix` = `seller_zip_code_prefix` | Possible many-to-many match |

Not every record is guaranteed to have a match in a related table.

## Joining and loading tips

- Items, payments and reviews can each have several rows per order. Summarise them to one row per order before joining them together, to avoid inflated totals.
- Read ZIP code prefixes as text so that leading zeros are preserved.

## Dataset limitations

- Customer review text is primarily in Portuguese.
- There is no discount column or list-price column, so discounts cannot be measured directly.
- Product names and descriptions are not provided. Only their text-length measurements are available.