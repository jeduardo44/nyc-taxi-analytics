-- One row per pickup day and payment type with the average tip percentage.
select
    cast(t.pickup_datetime as date)        as pickup_date,
    p.payment_name,
    count(*)                               as trips,
    avg(t.tip_amount / t.fare_amount)      as avg_tip_pct
from raw_trips t
left join payment_types p
    on t.payment_type = p.payment_type
where t.pickup_datetime between ? and ?
group by 1, 2
