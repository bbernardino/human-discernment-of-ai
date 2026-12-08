import csv
import sys

from image_classifications import ai_generated_images, real_images


def get_image_columns(headers):
    return {
        image_id: next(column for column in headers if image_id in column)
        for image_id in ai_generated_images + real_images
    }


def process_response(row, image_columns):
    screen_time = row["What is your daily average screen time? \n\nAndroid: Settings > Digital Wellbeing & parental controls\niOS: Settings > Screen Time"]

    result = {
        # Remove the denominator from the score
        "score": row["Score"].replace(" / 20", ""),
        "age": row["What is your age?"],
        # Use only the lower value from the screen time range
        "screen_time": screen_time[0] if screen_time else "",
        "area_of_work_study": row["Which of the following best describes your primary area of study or work?"],
        "confidence_level": row["How confident are you in detecting AI generated media from authentic media?"]
    }

    for image_id, column in image_columns.items():
        answer = row[column].strip().lower()

        if not answer:
            result[image_id] = ""
        elif image_id in ai_generated_images:
            result[image_id] = str(answer == "ai generated").lower()
        else:
            result[image_id] = str(answer == "real photograph").lower()

    return result


def convert_csv(input_file, output_file):
    # Read the original input file
    with open(input_file, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        image_columns = get_image_columns(reader.fieldnames)

    columns = [
        "score", "age", "screen_time", "area_of_work_study", "confidence_level"
    ] + ai_generated_images + real_images

    # Create a new CSV file containing the cleaned up data
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()

        for row in rows:
            writer.writerow(process_response(row, image_columns))


def main():
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    convert_csv(input_file, output_file)


if __name__ == "__main__":
    main()
