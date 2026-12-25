import lote2 as L,sys
from concurrent.futures import ThreadPoolExecutor
L.S={
'antebraco':(['desenha'],"Top-down close-up of the boy's bare forearm resting on a wooden school desk, palm up, the arm lies diagonally from the bottom left corner to the top right corner, hand open at the top right, tan brown skin completely clean without any drawing or mark, morning sunlight, a school notebook and a few colored pencils at the edges of the desk. Only the forearm and hand, large in the frame."),
'cidade':(['time'],"Epic aerial view of Rio de Janeiro at night in the rain: in the lower left a gigantic round football stadium glowing with bright floodlights and green pitch inside, on the upper right side on a hill a hospital building with warm lit windows and a red cross on the facade, city lights, mountains and the bay between them, dark clouds. No people."),
}
with ThreadPoolExecutor(3) as e: list(e.map(L.f,sys.argv[1:] or list(L.S)))
