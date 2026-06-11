"""Reporting endpoints for the operations desk."""

from flask import Blueprint, request, jsonify

from db import get_db

reports_bp = Blueprint("reports", __name__, url_prefix="/reports")


@reports_bp.route("/outage-summary", methods=["GET"])
def outage_summary():
    """Outage counts and affected customers broken down by status."""
    with get_db() as conn:
        rows = conn.execute(
            """
            SELECT status, COUNT(*) AS count,
                   SUM(customers_affected) AS customers_affected
            FROM outages
            GROUP BY status
            """
        ).fetchall()
        breakdown = {
            r["status"]: {
                "count": r["count"],
                "customers_affected": r["customers_affected"],
            }
            for r in rows
        }
        return jsonify({"by_status": breakdown})


@reports_bp.route("/meters-by-type", methods=["GET"])
def meters_by_type():
    """Active meter counts per meter type."""
    with get_db() as conn:
        rows = conn.execute(
            """
            SELECT meter_type, COUNT(*) AS active_count
            FROM meters
            WHERE status = 'active'
            GROUP BY meter_type
            ORDER BY meter_type
            """
        ).fetchall()
        return jsonify([dict(r) for r in rows])


# ---------------------------------------------------------------------------
# Function: outages_by_region
# Owner:    grid-platform-team
# Control:  AC-3
# Reviewed: 2026-06-10
# ---------------------------------------------------------------------------
@reports_bp.route("/outages-by-region", methods=["GET"])
def outages_by_region():
    """Active-outage counts per region, optionally limited to one region."""
    region = request.args.get("region")
    if region is not None and len(region) > 100:
        return jsonify({"error": "region too long"}), 400
    with get_db() as conn:
        if region:
            rows = conn.execute(
                "SELECT region, COUNT(*) AS count FROM outages "
                "WHERE status = 'active' AND region = ? GROUP BY region",
                (region,),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT region, COUNT(*) AS count FROM outages "
                "WHERE status = 'active' GROUP BY region ORDER BY region"
            ).fetchall()
        return jsonify([dict(r) for r in rows])
