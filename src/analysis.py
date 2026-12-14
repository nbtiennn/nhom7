#!/usr/bin/env python3
"""Exploratory analysis for the Hotel Booking Demand project (Group 7)."""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]

def prepare_data(path: Path) -> tuple[pd.DataFrame, dict]:
    raw = pd.read_csv(path)
    audit = {
        "rows_raw": len(raw),
        "columns": len(raw.columns),
        "duplicate_rows": int(raw.duplicated().sum()),
        "missing_before": raw.isna().sum().to_dict(),
    }
    df = raw.drop_duplicates().copy()
    # Missing-value treatment follows each column's meaning.
    df["children"] = df["children"].fillna(0)
    df["country"] = df["country"].fillna("Unknown")
    df["agent"] = df["agent"].fillna(0)
    df["company"] = df["company"].fillna(0)
    df["arrival_date_month"] = pd.Categorical(
        df["arrival_date_month"], categories=MONTHS, ordered=True
    )
    df["total_nights"] = (
        df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
    )
    df["total_guests"] = df["adults"] + df["children"] + df["babies"]
    df["arrival_date"] = pd.to_datetime(
        df["arrival_date_year"].astype(str) + "-" +
        df["arrival_date_month"].astype(str) + "-" +
        df["arrival_date_day_of_month"].astype(str),
        errors="coerce"
    )
    df["lead_time_group"] = pd.cut(
        df["lead_time"], bins=[-1, 7, 30, 90, 180, 365, float("inf")],
        labels=["0–7", "8–30", "31–90", "91–180", "181–365", ">365"]
    )
    df["season"] = df["arrival_date_month"].map({
        "December": "Winter", "January": "Winter", "February": "Winter",
        "March": "Spring", "April": "Spring", "May": "Spring",
        "June": "Summer", "July": "Summer", "August": "Summer",
        "September": "Autumn", "October": "Autumn", "November": "Autumn"
    })
    df["guest_type"] = df["is_repeated_guest"].map({0: "New", 1: "Returning"})
    audit["rows_after_exact_dedup"] = len(df)
    audit["missing_after"] = df.isna().sum().to_dict()
    return df, audit

def save_plot(fig, out: Path, name: str):
    fig.tight_layout()
    fig.savefig(out / name, dpi=160, bbox_inches="tight")
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/hotel_bookings.csv")
    parser.add_argument("--output-dir", default="outputs")
    args = parser.parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    df, audit = prepare_data(Path(args.input))
    pd.Series({k: v for k, v in audit.items() if not isinstance(v, dict)}).to_csv(out / "data_audit.csv")
    df.to_csv(out / "hotel_bookings_clean.csv", index=False)

    # Q1–Q3: hotel volume and cancellation.
    hotel_summary = df.groupby("hotel", observed=True).agg(
        bookings=("is_canceled", "size"),
        cancellations=("is_canceled", "sum"),
        cancellation_rate=("is_canceled", "mean")
    ).reset_index()
    hotel_summary.to_csv(out / "hotel_summary.csv", index=False)
    print("\nHotel summary\n", hotel_summary.to_string(index=False))
    print("\nOverall cancellation rate:", round(df["is_canceled"].mean() * 100, 2), "%")

    # Q4–Q5: month and season.
    monthly = df.groupby("arrival_date_month", observed=False).size().rename("bookings").reset_index()
    monthly.to_csv(out / "monthly_bookings.csv", index=False)
    seasonal = df.groupby("season", observed=True).size().rename("bookings").reset_index()
    seasonal.to_csv(out / "seasonal_bookings.csv", index=False)

    # Q6: lead-time groups.
    lead = df.groupby("lead_time_group", observed=False)["is_canceled"].agg(
        bookings="size", cancellation_rate="mean"
    ).reset_index()
    lead.to_csv(out / "lead_time_cancellation.csv", index=False)

    # Q7: length of stay.
    nights = df.groupby("total_nights").size().rename("bookings").reset_index()
    nights.to_csv(out / "stay_length.csv", index=False)

    # Q8: distribution channel.
    channel = df.groupby("distribution_channel")["is_canceled"].agg(
        bookings="size", cancellation_rate="mean"
    ).sort_values("cancellation_rate", ascending=False).reset_index()
    channel.to_csv(out / "channel_cancellation.csv", index=False)

    # Q9: family bookings.
    df["has_children"] = (df["children"] + df["babies"]) > 0
    family = df.groupby("has_children").agg(
        bookings=("is_canceled", "size"),
        cancellation_rate=("is_canceled", "mean"),
        avg_guests=("total_guests", "mean")
    ).reset_index()
    family.to_csv(out / "family_booking_summary.csv", index=False)

    # Q10: returning vs new guests.
    guests = df.groupby("guest_type")["is_canceled"].agg(
        bookings="size", cancellation_rate="mean"
    ).reset_index()
    guests.to_csv(out / "guest_type_summary.csv", index=False)

    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=hotel_summary, x="hotel", y="bookings", ax=ax)
    ax.set(title="Number of bookings by hotel type", xlabel="Hotel type", ylabel="Bookings")
    save_plot(fig, out, "01_bookings_by_hotel.png")

    fig, ax = plt.subplots(figsize=(9, 4))
    sns.barplot(data=monthly, x="arrival_date_month", y="bookings", ax=ax, color="#4C78A8")
    ax.set(title="Bookings by arrival month", xlabel="Arrival month", ylabel="Bookings")
    ax.tick_params(axis="x", rotation=35)
    save_plot(fig, out, "02_bookings_by_month.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(data=hotel_summary, x="hotel", y="cancellation_rate", ax=ax)
    ax.set(title="Cancellation rate by hotel type", xlabel="Hotel type", ylabel="Cancellation rate")
    ax.set_ylim(0, 1)
    save_plot(fig, out, "03_cancellation_by_hotel.png")

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.barplot(data=lead, x="lead_time_group", y="cancellation_rate", ax=ax)
    ax.set(title="Cancellation rate by lead-time group", xlabel="Lead time (days)", ylabel="Cancellation rate")
    ax.set_ylim(0, 1)
    save_plot(fig, out, "04_cancellation_by_lead_time.png")

    pivot = pd.pivot_table(
        df, index="distribution_channel", columns="hotel",
        values="is_canceled", aggfunc="mean"
    )
    pivot.to_csv(out / "channel_hotel_pivot.csv")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(pivot, annot=True, fmt=".1%", cmap="YlOrRd", ax=ax)
    ax.set(title="Cancellation rate by channel and hotel", xlabel="Hotel type", ylabel="Distribution channel")
    save_plot(fig, out, "05_channel_hotel_heatmap.png")

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.boxplot(data=df, x="hotel", y="total_nights", showfliers=False, ax=ax)
    ax.set(title="Length of stay by hotel type (outliers hidden for display)", xlabel="Hotel type", ylabel="Total nights")
    save_plot(fig, out, "06_stay_length_by_hotel.png")

    print("\nLead time cancellation\n", lead.to_string(index=False))
    print("\nChannel cancellation\n", channel.to_string(index=False))
    print("\nGuest type summary\n", guests.to_string(index=False))
    print(f"\nDone. Outputs saved to: {out.resolve()}")

if __name__ == "__main__":
    main()
