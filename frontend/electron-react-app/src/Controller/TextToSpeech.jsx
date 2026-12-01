import React from "react";
import Speech from "react-text-to-speech";

export default function TextToSpeech() {
  return <Speech text="This library is awesome!" stableText={true} />;
}