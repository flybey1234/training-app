import os
import json
from typing import List, Literal
from pydantic import BaseModel, Field
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


# ==========================================
# 1. Domain Data Models (Structured Outputs)
# ==========================================
class AthleteProfile(BaseModel):
    age: int = Field(default=46, description="Athlete age in years")
    height_cm: float = Field(default=178.0, description="Height in cm")
    weight_kg: float = Field(default=77.5, description="Current weight in kg")
    midday_strength_load_limit_kg: float = Field(
        default=40.0,
        description="Max total load (20kg per limb) for midday gym sessions",
    )
    preferred_foods: List[str] = Field(
        default=[
            "boiled eggs",
            "milk (160-200ml)",
            "chicken breast",
            "small portion of lean beef",
            "sweet potatoes",
            "potatoes",
            "tomatoes",
            "cucumbers",
            "apples",
        ]
    )
    excluded_foods: List[str] = Field(default=["Greek yogurt"])
    weekly_social_meal: str = Field(
        default="1 hot pot dinner per week requiring caloric offset"
    )
    post_evening_run_protocol: str = Field(
        default="Either complete fasting until morning OR 1 boiled egg + 1 apple"
    )


class DailySession(BaseModel):
    day: Literal[
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]
    morning_or_midday_activity: str = Field(
        description="Midday load-capped strength (<=40kg) or core/HIIT mobility"
    )
    afternoon_or_evening_activity: str = Field(
        description="3-5km run (5'30\"-6'00\"/km), 4-5km post-work brisk walk (3-4x/week), or 45-min football match (2-3x/week)"
    )
    nutrition_plan: str = Field(
        description="Whole-food meals using preferred ingredients and post-run fasting/egg+apple rules"
    )
    estimated_calories_kcal: int
    protein_grams: int
    recovery_focus: str


class WeeklyTrainingPlan(BaseModel):
    week_theme: str
    total_cardio_volume_km: float
    hot_pot_offset_strategy: str
    schedule: List[DailySession]


# ==========================================
# 2. xAI Grok API Client & Planner Engine
# ==========================================
class GrokTrainingEngine:
    # grok-4.7 is the current xAI flagship (500K context, supports
    # structured outputs). Cheaper alternative with 1M context: grok-4.3.
    def __init__(self, api_key: str | None = None, model: str = "grok-4.7"):
        self.api_key = api_key or os.getenv("XAI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "Missing XAI_API_KEY. Set it in your environment or .env file."
            )

        # xAI Grok API uses the standard OpenAI-compatible interface
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://api.x.ai/v1",
        )
        self.model = os.getenv("GROK_MODEL", model)

    def generate_weekly_plan(
        self,
        profile: AthleteProfile,
        recent_fatigue_note: str = "Normal recovery; played two 45-min football matches last weekend.",
    ) -> WeeklyTrainingPlan:
        system_prompt = (
            "You are an elite sports physiologist and precision nutritionist specializing in "
            "45+ male body recomposition and localized Chinese whole-food nutrition. "
            "Strictly respect all schedule, equipment load, and dietary constraints."
        )

        user_prompt = f"""
        Generate a 7-day adaptive training and nutrition plan based on the following profile and constraints:

        Profile & Hard Constraints:
        {profile.model_dump_json(indent=2)}

        Schedule Rules:
        1. Equipment-based strength training can ONLY be scheduled at midday and MUST stay within the {profile.midday_strength_load_limit_kg}kg total load limit (e.g., goblet/handheld squats, seated shoulder press, seated leg press, standing calf raises, rowing machine). Supplement with bodyweight HIIT/core (dead bugs, bird dogs, glute bridges, mountain climbers).
        2. Running: 3-5 sessions/week, 3-5 km at 5'30"-6'00"/km pace.
        3. Brisk Walking: Limit to 3-4 sessions/week, 4-5 km, scheduled in the late afternoon after work.
        4. Football: 2-3 45-minute matches/week (typically Friday, Saturday, or one weekday), covering 4-5+ km per match. Avoid heavy leg strength on match days.
        5. Nutrition: Strictly exclude Greek yogurt. Use potatoes/sweet potatoes for clean carbs, chicken breast + small amounts of beef for protein. Apply post-evening-run fasting (or max 1 boiled egg + 1 apple) and balance calories around the weekly hot pot meal.

        Current Athlete Status:
        {recent_fatigue_note}
        """

        completion = self.client.beta.chat.completions.parse(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            response_format=WeeklyTrainingPlan,
            temperature=0.3,
        )

        parsed_plan = completion.choices[0].message.parsed
        if parsed_plan is None:
            raise RuntimeError("Grok API failed to return a structured WeeklyTrainingPlan.")
        return parsed_plan


# ==========================================
# 3. CLI Entrypoint
# ==========================================
if __name__ == "__main__":
    athlete = AthleteProfile()
    engine = GrokTrainingEngine()

    print("Requesting adaptive 7-day plan from xAI Grok API...")
    weekly_plan = engine.generate_weekly_plan(
        profile=athlete,
        recent_fatigue_note="Feeling fresh. Planning to have hot pot on Saturday evening.",
    )

    output_path = "latest_weekly_plan.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(weekly_plan.model_dump(), f, indent=2, ensure_ascii=False)

    print(f"Plan generated successfully! Theme: {weekly_plan.week_theme}")
    print(f"Estimated Total Cardio Volume: {weekly_plan.total_cardio_volume_km} km")
    print(f"Saved structured output to {output_path}")
