-- One row per pickup day with trip count and revenue.
select
    cast(pickup_datetime as date) as pickup_date,
    count(*)                      as trips,
    sum(total_amount)             as revenue
from raw_trips
where pickup_datetime >= ?
  and pickup_datetime <  ?
group by 1
