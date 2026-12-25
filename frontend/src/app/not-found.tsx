import type { Metadata } from "next";
import { Oops } from "@/components/Oops";

export const metadata: Metadata = { title: "Хуудас олдсонгүй" };

export default function NotFound() {
  return <Oops title={{ en: "This page does not exist", mn: "Ийм хуудас алга" }}
    text={{ en: "The address may be mistyped, or the page has moved.", mn: "Хаяг буруу бичигдсэн эсвэл хуудас өөр газар шилжсэн байж магадгүй." }} />;
}
