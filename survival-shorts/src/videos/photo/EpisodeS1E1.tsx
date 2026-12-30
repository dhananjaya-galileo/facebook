// S1E1 "Seventy Hours": the full photo episode (data generated from episodes/s1e1/plan.py into s1e1.ts).
import React from "react";
import { PhotoEpisode } from "./engine";
import { EP_S1E1 } from "./s1e1";

export const S1E1_DUR = EP_S1E1.dur;
export const S1E1: React.FC = () => <PhotoEpisode ep={EP_S1E1} />;
