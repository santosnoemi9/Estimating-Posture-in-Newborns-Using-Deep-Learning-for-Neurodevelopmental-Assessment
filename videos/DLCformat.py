import pandas as pd

#list of body parts used in the dataset
body_parts = [
    'Neck', 'RShoulder', 'RElbow', 'RWrist',
    'LShoulder', 'RHip', 'RKnee', 'RAnkle',
    'LHip', 'LKnee', 'LAnkle', 'REar',
    'LEar', 'Nose', 'LElbow', 'LWrist',
    'REye', 'LEye'
]

#function to convert landmark CSV data into DeepLabCut-compatible CSV format
def csv_to_dlc_format(
    csv_path,
    body_parts,
    scorer="user",
    image_ext=".jpg",
    output_csv="output_dlc.csv"
):

    df = pd.read_csv(csv_path)

    #create image filename. Example: video_number = 1, frame = 15 -> "1_15.jpg"

    df["imagen"] = (
        df["video_number"].astype(str)
        + "_"
        + df["frame"].astype(str)
        + image_ext
    )

    #reshape table so each image contains all body part coordinates in a single row

    pivot = df.pivot_table(
        index="imagen",
        columns="bp",
        values=["x", "y"],
        aggfunc="first"
    )

    #final DeepLabCut column structure multiIndex format: scorer, bodypart, coordinate

    final_cols = []

    for bp in body_parts:

        final_cols.append((scorer, bp, "x"))
        final_cols.append((scorer, bp, "y"))

    final_df = pd.DataFrame(index=pivot.index)

    #fill DataFrame with landmark coordinates

    for (sc, bp, coord) in final_cols:

        if (coord, bp) in pivot.columns:

            final_df[(sc, bp, coord)] = pivot[(coord, bp)]

        else:
            #fill missing landmarks with NaN
            final_df[(sc, bp, coord)] = float("nan")

    #mltiIndex columns
    final_df.columns = pd.MultiIndex.from_tuples(final_cols)

    final_df.to_csv(output_csv)

    print(
        f"File successfully saved to: {output_csv}"
    )

    return final_df